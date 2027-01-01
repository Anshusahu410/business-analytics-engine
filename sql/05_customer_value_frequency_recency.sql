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

    SELECT
        MAX(InvoiceDate) AS Reference_Date

    FROM retail_transactions
),

customer_ranking AS (

    SELECT
        c.*,

        DATEDIFF(
            r.Reference_Date,
            c.Last_Purchase_Date
        ) AS Days_Since_Last_Purchase,

        ROW_NUMBER() OVER (
            ORDER BY c.Total_Revenue DESC, c.CustomerID
        ) AS Revenue_Rank,

        COUNT(*) OVER () AS Total_Customers

    FROM customer_metrics AS c
    CROSS JOIN reference_date AS r
),

customer_segments AS (

    SELECT
        CustomerID,
        Total_Orders,
        Total_Revenue,
        Days_Since_Last_Purchase,

        CASE
            WHEN Revenue_Rank <= CEIL(Total_Customers * 0.10)
                THEN 'High Value'

            WHEN Revenue_Rank <= CEIL(Total_Customers * 0.50)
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

    FROM customer_ranking
)

SELECT
    Value_Segment,
    Frequency_Segment,
    Recency_Segment,

    COUNT(*) AS Total_Customers,

    ROUND(
        SUM(Total_Revenue), 2
    ) AS Total_Revenue,

    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (), 2
    ) AS Customer_Percentage,

    ROUND(
        SUM(Total_Revenue) * 100.0 /
        SUM(SUM(Total_Revenue)) OVER (), 2
    ) AS Revenue_Share_Percentage,

    ROUND(
        SUM(Total_Revenue) / COUNT(*), 2
    ) AS Average_Revenue_Per_Customer

FROM customer_segments

GROUP BY
    Value_Segment,
    Frequency_Segment,
    Recency_Segment

ORDER BY
    CASE Value_Segment
        WHEN 'High Value' THEN 1
        WHEN 'Medium Value' THEN 2
        ELSE 3
    END,

    CASE Frequency_Segment
        WHEN 'Frequent' THEN 1
        WHEN 'Regular' THEN 2
        WHEN 'Occasional' THEN 3
        ELSE 4
    END,

    CASE Recency_Segment
        WHEN 'Active' THEN 1
        WHEN 'At Risk' THEN 2
        WHEN 'Inactive' THEN 3
        ELSE 4
    END;