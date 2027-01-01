WITH customer_metrics AS (
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS Total_Orders,
        ROUND(SUM(Line_Amount), 2) AS Total_Revenue,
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
        rd.Reference_Date,
        DATEDIFF(
            rd.Reference_Date,
            cm.Last_Purchase_Date
        ) AS Days_Since_Last_Purchase
    FROM customer_metrics cm
    CROSS JOIN reference_date rd
),

customer_segments AS (
    SELECT
        *,
        CASE
            WHEN Total_Orders > 20 THEN 'Frequent'
            WHEN Total_Orders >= 6 THEN 'Regular'
            WHEN Total_Orders >= 2 THEN 'Occasional'
            ELSE 'One-Time'
        END AS Frequency_Segment,

        CASE
            WHEN Days_Since_Last_Purchase <= 30 THEN 'Active'
            WHEN Days_Since_Last_Purchase <= 90 THEN 'At Risk'
            WHEN Days_Since_Last_Purchase <= 180 THEN 'Inactive'
            ELSE 'Dormant'
        END AS Recency_Segment
    FROM customer_recency
),

ranked_customers AS (
    SELECT
        *,
        PERCENT_RANK() OVER (
            ORDER BY Total_Revenue DESC
        ) AS Revenue_Percentile
    FROM customer_segments
),

final_segments AS (
    SELECT
        *,
        CASE
            WHEN Revenue_Percentile <= 0.10 THEN 'High Value'
            WHEN Revenue_Percentile <= 0.50 THEN 'Medium Value'
            ELSE 'Low Value'
        END AS Value_Segment
    FROM ranked_customers
)

SELECT
    Campaign_Priority,
    COUNT(*) AS Total_Customers,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS Customer_Percentage,
    ROUND(SUM(Total_Revenue), 2) AS Historical_Revenue
FROM (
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
    FROM final_segments
) AS campaign_data
GROUP BY Campaign_Priority
ORDER BY Total_Customers DESC;