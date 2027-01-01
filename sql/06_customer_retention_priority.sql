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
        c.*,

        DATEDIFF(
            r.Reference_Date,
            c.Last_Purchase_Date
        ) AS Days_Since_Last_Purchase

    FROM customer_metrics c
    CROSS JOIN reference_date r
),

customer_segments AS (

    SELECT
        CustomerID,
        Total_Orders,
        Total_Revenue,
        Days_Since_Last_Purchase,

        CASE
            WHEN Total_Revenue_Rank <= CEIL(Total_Customers * 0.10)
                THEN 'High Value'
            WHEN Total_Revenue_Rank <= CEIL(Total_Customers * 0.50)
                THEN 'Medium Value'
            ELSE 'Low Value'
        END AS Value_Segment,

        CASE
            WHEN Total_Orders = 1 THEN 'One-Time'
            WHEN Total_Orders BETWEEN 2 AND 5 THEN 'Occasional'
            WHEN Total_Orders BETWEEN 6 AND 20 THEN 'Regular'
            ELSE 'Frequent'
        END AS Frequency_Segment,

        CASE
            WHEN Days_Since_Last_Purchase <= 30 THEN 'Active'
            WHEN Days_Since_Last_Purchase <= 90 THEN 'At Risk'
            WHEN Days_Since_Last_Purchase <= 180 THEN 'Inactive'
            ELSE 'Dormant'
        END AS Recency_Segment

    FROM (

        SELECT
            *,
            ROW_NUMBER() OVER (
                ORDER BY Total_Revenue DESC, CustomerID
            ) AS Total_Revenue_Rank,

            COUNT(*) OVER () AS Total_Customers

        FROM customer_recency

    ) ranked_customers
),

customer_priority AS (

    SELECT
        *,

        CASE

            WHEN Value_Segment = 'High Value'
                 AND Recency_Segment = 'Active'
                THEN 'VIP Retention'

            WHEN Value_Segment = 'High Value'
                 AND Recency_Segment IN ('At Risk', 'Inactive', 'Dormant')
                THEN 'High Priority Reactivation'

            WHEN Value_Segment = 'Medium Value'
                 AND Recency_Segment IN ('At Risk', 'Inactive', 'Dormant')
                THEN 'Medium Priority Reactivation'

            WHEN Value_Segment = 'Medium Value'
                 AND Recency_Segment = 'Active'
                THEN 'Growth and Upselling'

            WHEN Value_Segment = 'Low Value'
                 AND Recency_Segment = 'Active'
                THEN 'Low-Cost Engagement'

            ELSE 'Low Priority Win-Back'

        END AS Campaign_Priority

    FROM customer_segments
)

SELECT
    Campaign_Priority,

    COUNT(*) AS Total_Customers,

    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (), 2
    ) AS Customer_Percentage,

    ROUND(
        SUM(Total_Revenue), 2
    ) AS Historical_Revenue,

    ROUND(
        SUM(Total_Revenue) * 100.0 /
        SUM(SUM(Total_Revenue)) OVER (), 2
    ) AS Revenue_Share_Percentage,

    ROUND(
        AVG(Total_Revenue), 2
    ) AS Average_Revenue_Per_Customer

FROM customer_priority

GROUP BY Campaign_Priority

ORDER BY
    CASE Campaign_Priority
        WHEN 'VIP Retention' THEN 1
        WHEN 'High Priority Reactivation' THEN 2
        WHEN 'Medium Priority Reactivation' THEN 3
        WHEN 'Growth and Upselling' THEN 4
        WHEN 'Low-Cost Engagement' THEN 5
        ELSE 6
    END;