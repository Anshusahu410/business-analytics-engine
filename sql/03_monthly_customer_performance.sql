USE online_retail_analytics;

SELECT
    YEAR(InvoiceDate) AS Sales_Year,
    MONTH(InvoiceDate) AS Sales_Month,
    MONTHNAME(InvoiceDate) AS Month_Name,

    COUNT(DISTINCT CustomerID) AS Monthly_Active_Customers

FROM retail_transactions

WHERE CustomerID IS NOT NULL

GROUP BY
    YEAR(InvoiceDate),
    MONTH(InvoiceDate),
    MONTHNAME(InvoiceDate)

ORDER BY
    Sales_Year,
    Sales_Month;
    
USE online_retail_analytics;

WITH monthly_customers AS (

    SELECT
        YEAR(InvoiceDate) AS Sales_Year,
        MONTH(InvoiceDate) AS Sales_Month,
        MONTHNAME(InvoiceDate) AS Month_Name,

        COUNT(DISTINCT CustomerID) AS Monthly_Active_Customers

    FROM retail_transactions

    WHERE CustomerID IS NOT NULL

    GROUP BY
        YEAR(InvoiceDate),
        MONTH(InvoiceDate),
        MONTHNAME(InvoiceDate)
),

customer_growth AS (

    SELECT
        Sales_Year,
        Sales_Month,
        Month_Name,
        Monthly_Active_Customers,

        LAG(Monthly_Active_Customers) OVER (
            ORDER BY Sales_Year, Sales_Month
        ) AS Previous_Month_Customers

    FROM monthly_customers
)

SELECT
    Sales_Year,
    Sales_Month,
    Month_Name,
    Monthly_Active_Customers,
    Previous_Month_Customers,

    ROUND(
        (
            Monthly_Active_Customers - Previous_Month_Customers
        ) / NULLIF(Previous_Month_Customers, 0) * 100,
        2
    ) AS Customer_Growth_Percentage

FROM customer_growth

ORDER BY
    Sales_Year,
    Sales_Month;
    

WITH customer_orders AS (

    SELECT
        CustomerID,

        COUNT(DISTINCT InvoiceNo) AS Total_Orders,

        ROUND(SUM(Line_Amount), 2) AS Total_Revenue,

        SUM(Quantity) AS Total_Units,

        MIN(InvoiceDate) AS First_Purchase_Date,

        MAX(InvoiceDate) AS Last_Purchase_Date

    FROM retail_transactions

    WHERE CustomerID IS NOT NULL

    GROUP BY CustomerID
)

SELECT
    CustomerID,
    Total_Orders,
    Total_Revenue,
    Total_Units,
    First_Purchase_Date,
    Last_Purchase_Date,

    CASE
        WHEN Total_Orders = 1 THEN 'One-Time Customer'
        ELSE 'Repeat Customer'
    END AS Customer_Type

FROM customer_orders

ORDER BY Total_Orders DESC;

WITH customer_orders AS (

    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS Total_Orders,
        SUM(Line_Amount) AS Total_Revenue

    FROM retail_transactions

    WHERE CustomerID IS NOT NULL

    GROUP BY CustomerID
),

customer_classification AS (

    SELECT
        CustomerID,
        Total_Orders,
        Total_Revenue,

        CASE
            WHEN Total_Orders = 1 THEN 'One-Time Customer'
            ELSE 'Repeat Customer'
        END AS Customer_Type

    FROM customer_orders
)

SELECT
    Customer_Type,

    COUNT(*) AS Total_Customers,

    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2
    ) AS Customer_Percentage,

    ROUND(SUM(Total_Revenue), 2) AS Total_Revenue,

    ROUND(
        SUM(Total_Revenue) * 100.0 /
        SUM(SUM(Total_Revenue)) OVER (), 2
    ) AS Revenue_Percentage

FROM customer_classification

GROUP BY Customer_Type
ORDER BY Total_Customers DESC;