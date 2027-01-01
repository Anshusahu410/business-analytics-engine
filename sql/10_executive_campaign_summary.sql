USE online_retail_analytics;

WITH customer_metrics AS (
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS Total_Orders,
        SUM(Line_Amount) AS Total_Revenue,
        MAX(InvoiceDate) AS Last_Purchase_Date
    FROM retail_transactions
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
),

reference_date AS (
    SELECT MAX(InvoiceDate) AS Reference_Date
    FROM retail_transactions
),

customer_recency AS (
    SELECT
        cm.*,
        DATEDIFF(
            rd.Reference_Date,
            cm.Last_Purchase_Date
        ) AS Days_Since_Last_Purchase
    FROM customer_metrics cm
    CROSS JOIN reference_date rd
),

ranked_customers AS (
    SELECT
        *,
        PERCENT_RANK() OVER (
            ORDER BY Total_Revenue DESC
        ) AS Revenue_Percentile
    FROM customer_recency
),

customer_segments AS (
    SELECT
        *,
        CASE
            WHEN Revenue_Percentile <= 0.10 THEN 'High Value'
            WHEN Revenue_Percentile <= 0.50 THEN 'Medium Value'
            ELSE 'Low Value'
        END AS Value_Segment,

        CASE
            WHEN Days_Since_Last_Purchase <= 30 THEN 'Active'
            WHEN Days_Since_Last_Purchase <= 90 THEN 'At Risk'
            WHEN Days_Since_Last_Purchase <= 180 THEN 'Inactive'
            ELSE 'Dormant'
        END AS Recency_Segment

    FROM ranked_customers
),

campaign_customers AS (
    SELECT
        *,
        CASE
            WHEN Value_Segment = 'High Value'
                 AND Recency_Segment = 'Active'
                THEN 'VIP Retention'

            WHEN Value_Segment = 'High Value'
                THEN 'High Priority Reactivation'

            WHEN Value_Segment = 'Medium Value'
                 AND Recency_Segment != 'Active'
                THEN 'Medium Priority Reactivation'

            WHEN Value_Segment = 'Medium Value'
                THEN 'Growth and Upselling'

            WHEN Value_Segment = 'Low Value'
                 AND Recency_Segment = 'Active'
                THEN 'Low-Cost Engagement'

            ELSE 'Low Priority Win-Back'
        END AS Campaign_Priority

    FROM customer_segments
),

campaign_summary AS (
    SELECT
        Campaign_Priority,
        COUNT(*) AS Total_Customers,
        ROUND(SUM(Total_Revenue), 2) AS Historical_Revenue,

        ROUND(
            AVG(Total_Revenue), 2
        ) AS Average_Revenue_Per_Customer,

        ROUND(
            AVG(Total_Orders), 2
        ) AS Average_Orders_Per_Customer,

        ROUND(
            AVG(Days_Since_Last_Purchase), 2
        ) AS Average_Days_Since_Last_Purchase

    FROM campaign_customers
    GROUP BY Campaign_Priority
),

campaign_percentages AS (
    SELECT
        *,
        ROUND(
            Total_Customers * 100.0 /
            SUM(Total_Customers) OVER (),
            2
        ) AS Customer_Percentage,

        ROUND(
            Historical_Revenue * 100.0 /
            SUM(Historical_Revenue) OVER (),
            2
        ) AS Revenue_Contribution_Percentage

    FROM campaign_summary
)

SELECT
    RANK() OVER (
        ORDER BY Revenue_Contribution_Percentage DESC
    ) AS Revenue_Rank,

    Campaign_Priority,
    Total_Customers,
    Customer_Percentage,
    Historical_Revenue,
    Revenue_Contribution_Percentage,
    Average_Revenue_Per_Customer,
    Average_Orders_Per_Customer,
    Average_Days_Since_Last_Purchase,

    CASE
        WHEN Campaign_Priority = 'VIP Retention'
            THEN 'Protect high-value customers'

        WHEN Campaign_Priority = 'High Priority Reactivation'
            THEN 'Launch personalised win-back campaigns'

        WHEN Campaign_Priority = 'Medium Priority Reactivation'
            THEN 'Test targeted reactivation offers'

        WHEN Campaign_Priority = 'Growth and Upselling'
            THEN 'Focus on cross-selling and upselling'

        WHEN Campaign_Priority = 'Low-Cost Engagement'
            THEN 'Use low-cost engagement campaigns'

        ELSE 'Use automated low-cost win-back campaigns'
    END AS Recommended_Action

FROM campaign_percentages

ORDER BY Revenue_Rank;