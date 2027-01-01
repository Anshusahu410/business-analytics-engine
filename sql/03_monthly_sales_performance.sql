USE online_retail_analytics;

SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,
    ROUND(SUM(Line_Amount), 2) AS Monthly_Revenue

FROM retail_transactions

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;
    
    
SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,
    SUM(Quantity) AS Monthly_Units_Sold

FROM retail_transactions

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;
    

SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,
    COUNT(DISTINCT InvoiceNo) AS Monthly_Orders

FROM retail_transactions

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;


SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,

    ROUND(SUM(Line_Amount), 2) AS Monthly_Revenue,

    COUNT(DISTINCT InvoiceNo) AS Monthly_Orders,

    ROUND(
        SUM(Line_Amount) / COUNT(DISTINCT InvoiceNo),
        2
    ) AS Average_Order_Value

FROM retail_transactions

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;    


WITH monthly_sales AS (
    SELECT
        YEAR(InvoiceDate) AS Sales_Year,
        MONTH(InvoiceDate) AS Sales_Month,
        MONTHNAME(InvoiceDate) AS Month_Name,
        SUM(Line_Amount) AS Monthly_Revenue

    FROM retail_transactions

    GROUP BY
        YEAR(InvoiceDate),
        MONTH(InvoiceDate),
        MONTHNAME(InvoiceDate)
),

revenue_comparison AS (
    SELECT
        *,
        LAG(Monthly_Revenue) OVER (
            ORDER BY Sales_Year, Sales_Month
        ) AS Previous_Month_Revenue

    FROM monthly_sales
)

SELECT
    Sales_Year,
    Sales_Month,
    Month_Name,
    ROUND(Monthly_Revenue, 2) AS Monthly_Revenue,
    ROUND(Previous_Month_Revenue, 2) AS Previous_Month_Revenue,

    ROUND(
        (Monthly_Revenue - Previous_Month_Revenue)
        / NULLIF(Previous_Month_Revenue, 0) * 100,
        2
    ) AS Revenue_Growth_Percentage

FROM revenue_comparison

ORDER BY Sales_Year, Sales_Month;    


SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,

    SUM(Quantity) AS Monthly_Units,
    COUNT(DISTINCT InvoiceNo) AS Monthly_Orders,

    ROUND(
        SUM(Quantity) / COUNT(DISTINCT InvoiceNo),
        2
    ) AS Average_Units_Per_Order

FROM retail_transactions

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;
    


SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,

    ROUND(SUM(Line_Amount), 2) AS Monthly_Revenue,

    SUM(Quantity) AS Monthly_Units,

    COUNT(DISTINCT InvoiceNo) AS Monthly_Orders,

    ROUND(
        SUM(Line_Amount) / COUNT(DISTINCT InvoiceNo), 2
    ) AS Average_Order_Value,

    ROUND(
        SUM(Quantity) / COUNT(DISTINCT InvoiceNo), 2
    ) AS Average_Units_Per_Order

FROM retail_transactions

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;
    
WITH monthly_sales AS (
    SELECT
        YEAR(InvoiceDate) AS Sales_Year,
        MONTH(InvoiceDate) AS Sales_Month,
        MONTHNAME(InvoiceDate) AS Month_Name,
        ROUND(SUM(Line_Amount), 2) AS Monthly_Revenue
    FROM retail_transactions
    GROUP BY
        YEAR(InvoiceDate),
        MONTH(InvoiceDate),
        MONTHNAME(InvoiceDate)
),

revenue_comparison AS (
    SELECT
        Sales_Year,
        Sales_Month,
        Month_Name,
        Monthly_Revenue,

        LAG(Monthly_Revenue) OVER (
            ORDER BY Sales_Year, Sales_Month
        ) AS Previous_Month_Revenue

    FROM monthly_sales
)

SELECT
    Sales_Year,
    Sales_Month,
    Month_Name,
    Monthly_Revenue,
    Previous_Month_Revenue,

    ROUND(
        (Monthly_Revenue - Previous_Month_Revenue)
        / NULLIF(Previous_Month_Revenue, 0) * 100,
        2
    ) AS Revenue_Growth_Percentage

FROM revenue_comparison
ORDER BY Sales_Year, Sales_Month;