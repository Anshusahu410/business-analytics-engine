
USE online_retail_analytics;

-- ==========================================
-- 1. Overall transaction count and revenue
-- ==========================================

SELECT
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Line_Amount), 2) AS Total_Revenue
FROM retail_transactions;


-- ==========================================
-- 2. Identify duplicate transaction groups
-- ==========================================

SELECT
    COUNT(*) AS Potential_Duplicate_Groups,
    SUM(Occurrences - 1) AS Excess_Rows,
    ROUND(
        SUM((Occurrences - 1) * Line_Amount), 2
    ) AS Potential_Excess_Revenue
FROM (
    SELECT
        InvoiceNo,
        StockCode,
        Description,
        Quantity,
        InvoiceDate,
        UnitPrice,
        CustomerID,
        Country,
        Line_Amount,
        COUNT(*) AS Occurrences
    FROM retail_transactions
    GROUP BY
        InvoiceNo,
        StockCode,
        Description,
        Quantity,
        InvoiceDate,
        UnitPrice,
        CustomerID,
        Country,
        Line_Amount
    HAVING COUNT(*) > 1
) AS duplicate_groups;


-- ==========================================
-- 3. Top 10 repeated transaction combinations
-- ==========================================

SELECT
    InvoiceNo,
    StockCode,
    Description,
    Quantity,
    InvoiceDate,
    UnitPrice,
    CustomerID,
    COUNT(*) AS Occurrences,
    ROUND(SUM(Line_Amount), 2) AS Recorded_Revenue
FROM retail_transactions
GROUP BY
    InvoiceNo,
    StockCode,
    Description,
    Quantity,
    InvoiceDate,
    UnitPrice,
    CustomerID,
    Country,
    Line_Amount
HAVING COUNT(*) > 1
ORDER BY Occurrences DESC
LIMIT 10;


-- ==========================================
-- 4. Investigate invoice 555524
-- ==========================================

SELECT
    InvoiceNo,
    StockCode,
    Description,
    Quantity,
    InvoiceDate,
    UnitPrice,
    CustomerID,
    Country,
    Line_Amount
FROM retail_transactions
WHERE InvoiceNo = '555524'
ORDER BY InvoiceDate, StockCode;


-- ==========================================
-- 5. Investigate repeated product 22698
-- ==========================================

SELECT
    InvoiceNo,
    StockCode,
    Description,
    COUNT(*) AS Transaction_Rows,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Line_Amount), 2) AS Total_Revenue,
    MIN(InvoiceDate) AS First_Recorded,
    MAX(InvoiceDate) AS Last_Recorded
FROM retail_transactions
WHERE InvoiceNo = '555524'
  AND StockCode = '22698'
GROUP BY
    InvoiceNo,
    StockCode,
    Description;


-- ==========================================
-- 6. Check quantity and price consistency
-- ==========================================

SELECT
    Quantity,
    UnitPrice,
    COUNT(*) AS Occurrences,
    ROUND(SUM(Line_Amount), 2) AS Total_Revenue
FROM retail_transactions
WHERE InvoiceNo = '555524'
  AND StockCode = '22698'
GROUP BY
    Quantity,
    UnitPrice
ORDER BY Occurrences DESC;


-- ==========================================
-- 7. Calculate potential business impact
-- ==========================================

SELECT
    ROUND(
        SUM(Occurrences - 1) * 100.0 / MAX(Total_Rows),
        2
    ) AS Excess_Row_Percentage,

    ROUND(
        SUM((Occurrences - 1) * Line_Amount) * 100.0
        / MAX(Total_Revenue),
        2
    ) AS Potential_Revenue_Impact_Percentage

FROM (
    SELECT
        Line_Amount,
        COUNT(*) AS Occurrences,
        SUM(COUNT(*)) OVER () AS Total_Rows,
        SUM(SUM(Line_Amount)) OVER () AS Total_Revenue
    FROM retail_transactions
    GROUP BY
        InvoiceNo,
        StockCode,
        Description,
        Quantity,
        InvoiceDate,
        UnitPrice,
        CustomerID,
        Country,
        Line_Amount
) AS duplicate_groups
WHERE Occurrences > 1;
