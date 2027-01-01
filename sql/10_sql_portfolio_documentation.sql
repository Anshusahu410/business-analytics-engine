/*
=========================================================
SQL PORTFOLIO PROJECT
Online Retail Business Analytics
=========================================================

Database: online_retail_analytics
Table: retail_transactions
SQL Version: MySQL 8.0

PROJECT OBJECTIVE:
Analyse online retail transaction data to identify
sales trends, customer behaviour, retention opportunities,
and campaign effectiveness.

BUSINESS AREAS COVERED:

1. Monthly Sales Performance
2. Monthly Customer Performance
3. Customer Recency Analysis
4. Customer Value and Frequency Segmentation
5. Customer Retention Priority
6. Customer Campaign List
7. Campaign Effectiveness
8. Campaign Opportunity Ranking

KEY SQL CONCEPTS USED:

- Aggregate Functions
- GROUP BY and HAVING
- Common Table Expressions (CTEs)
- Window Functions
- LAG() and RANK()
- CASE Statements
- Date Functions
- Subqueries
- Customer Segmentation

=========================================================
*/

/*
=========================================================
ANALYSIS 01: DUPLICATE DATA QUALITY ANALYSIS
=========================================================

BUSINESS OBJECTIVE:
Identify repeated transaction records and understand
their potential impact on sales reporting.

ANALYTICAL APPROACH:
1. Identify repeated invoice-product combinations.
2. Identify exact matching transaction records.
3. Calculate duplicate groups and excess occurrences.
4. Investigate repeated records within individual invoices.
5. Estimate potential revenue impact.

SQL TECHNIQUES USED:
- GROUP BY
- HAVING
- COUNT()
- SUM()
- Aggregate subqueries
- ORDER BY
- LIMIT

KEY FINDINGS:
- Total transaction rows: 527,937
- Potential duplicate groups: 4,841
- Potential excess occurrences: 5,221
- Invoices containing duplicate groups: 1,906
- Potential excess revenue: £24,213.74
- Potential excess row percentage: 0.99%
- Potential revenue impact: 0.24%

BUSINESS INTERPRETATION:
Repeated records may affect sales reporting if they
represent erroneous duplicate transactions.

However, identical transaction attributes do not prove
that a transaction is invalid.

RECOMMENDATION:
Preserve the original records and investigate potential
duplicates before applying any deletion or correction.

=========================================================
*/

/*
=========================================================
ANALYSIS 02: MONTHLY SALES PERFORMANCE
=========================================================

BUSINESS OBJECTIVE:
Evaluate monthly sales performance and identify revenue
trends, order volume and changes in customer spending.

KEY METRICS:
1. Monthly Revenue
2. Monthly Units Sold
3. Monthly Orders
4. Average Order Value (AOV)
5. Average Units per Order
6. Previous Month Revenue
7. Month-over-Month Revenue Growth

SQL TECHNIQUES USED:
- YEAR(), MONTH(), MONTHNAME()
- SUM()
- COUNT(DISTINCT)
- GROUP BY
- Common Table Expressions (CTEs)
- LAG()
- NULLIF()
- ROUND()

KEY FINDINGS:
- Highest monthly revenue: November 2011
- Highest monthly units sold: November 2011
- Highest monthly order count: November 2011
- November revenue: £1,458,895.53
- November orders: 2,751
- November AOV: £530.31
- November average units per order: 272.67
- Strong revenue growth in September and November 2011.

BUSINESS INTERPRETATION:
November's strong revenue performance was associated
with higher order volume and units sold, rather than
an increase in average order value.

DATA LIMITATION:
December 2011 contains data only through 9 December.
Its figures should not be compared directly with
complete calendar months.

RECOMMENDATION:
Investigate the business drivers behind strong sales
months and monitor revenue, order volume and AOV together.

=========================================================
*/

/*
=========================================================
ANALYSIS 03: MONTHLY CUSTOMER PERFORMANCE
=========================================================

BUSINESS OBJECTIVE:
Understand monthly customer activity, repeat purchasing
behaviour and customer contribution to business revenue.

KEY METRICS:
1. Monthly Active Customers
2. Month-over-Month Customer Growth
3. Repeat vs One-Time Customers
4. Customer Value Segmentation
5. Purchase Frequency Segmentation
6. Customer Recency
7. Combined Customer Segmentation

SQL TECHNIQUES USED:
- COUNT(DISTINCT)
- GROUP BY
- Common Table Expressions (CTEs)
- LAG()
- ROW_NUMBER()
- PERCENT_RANK()
- DATEDIFF()
- CASE Statements
- Aggregate Functions
- Window Functions

KEY FINDINGS:
- Total identified customers: 4,334
- Repeat customers: 2,829 (65.27%)
- One-time customers: 1,505 (34.73%)
- Repeat customers contributed 92.82% of identified revenue.
- November 2011 had the highest monthly active customers:
  1,660.
- High Value customers contributed approximately 61.35%
  of identified customer revenue.
- Frequent customers represented 2.17% of customers
  and contributed 30.12% of identified revenue.

BUSINESS INTERPRETATION:
A relatively small group of frequent and high-value
customers contributes a substantial share of revenue.
This highlights the importance of customer retention
and targeted engagement strategies.

DATA LIMITATIONS:
- Customers with missing CustomerID are excluded from
  customer-level analysis.
- Repeat purchase behaviour is measured only within
  the available historical observation period.
- Customer segments are analytical classifications,
  not universal industry standards.
- December 2011 data is incomplete.

RECOMMENDATION:
Prioritise retention of valuable customers while
developing targeted strategies to encourage repeat
purchases among one-time and occasional customers.

=========================================================
*/

/*
=========================================================
ANALYSIS 04: CUSTOMER RETENTION & CAMPAIGN PRIORITISATION
=========================================================

BUSINESS OBJECTIVE:
Identify customers who require retention or reactivation
and classify them into actionable marketing campaigns.

ANALYTICAL APPROACH:
1. Calculate customer recency using the latest transaction date.
2. Combine customer value, purchase frequency and recency.
3. Classify customers into retention priority groups.
4. Assign suitable marketing campaign categories.
5. Evaluate campaign groups using historical customer data.

CAMPAIGN CATEGORIES:
- VIP Retention
- High Priority Reactivation
- Medium Priority Reactivation
- Growth and Upselling
- Low-Cost Engagement
- Low Priority Win-Back

KEY FINDINGS:
- VIP Retention: 346 customers, 53.07% of identified revenue.
- High Priority Reactivation: 88 customers, 8.28%.
- Medium Priority Reactivation: 898 customers, 14.77%.
- Growth and Upselling: 835 customers, 16.01%.
- Low-Cost Engagement: 485 customers, 1.93%.
- Low Priority Win-Back: 1,682 customers, 5.94%.

SQL TECHNIQUES USED:
- CTEs
- CASE Statements
- DATEDIFF()
- PERCENT_RANK()
- Window Functions
- Aggregate Functions
- ORDER BY
- Ranking and segmentation

BUSINESS INTERPRETATION:
High-value active customers represent an important
revenue base and should receive retention attention.

High-value inactive customers represent a reactivation
opportunity, while medium-value active customers may
respond to growth and upselling initiatives.

RECOMMENDATION:
Use customer value and recency to prioritise campaigns.
Measure actual campaign results before concluding
which campaign delivers the best return.

DATA LIMITATIONS:
- Campaign categories are analytical recommendations.
- Historical revenue is not actual campaign performance.
- Campaign costs, conversions and control-group results
  are not available.
- Customer analysis excludes missing CustomerID records.

=========================================================
*/

/*
=========================================================
ANALYSIS 05: CAMPAIGN OPPORTUNITY RANKING
=========================================================

BUSINESS OBJECTIVE:
Prioritise customer campaigns by evaluating their
potential business importance using historical data.

ANALYTICAL APPROACH:
1. Evaluate campaign revenue contribution.
2. Compare the number of customers in each campaign.
3. Evaluate average customer recency.
4. Calculate a weighted opportunity score.
5. Rank campaigns based on the calculated score.

SCORING METHODOLOGY:
- Revenue contribution percentile: 50%
- Customer count percentile: 25%
- Average recency percentile: 25%

KEY FINDINGS:
- Medium Priority Reactivation ranked first.
- Growth and Upselling ranked second.
- Low Priority Win-Back ranked second.
- VIP Retention ranked fourth.
- High Priority Reactivation ranked fifth.
- Low-Cost Engagement ranked sixth.

BUSINESS INTERPRETATION:
Medium Priority Reactivation ranked highest under
the selected scoring methodology.

VIP Retention remains strategically important because
it represents the largest historical revenue contribution.

SQL TECHNIQUES USED:
- CTEs
- PERCENT_RANK()
- RANK()
- Window Functions
- Weighted Score Calculation
- ORDER BY

DATA LIMITATIONS:
- The score is an exploratory prioritisation measure.
- It does not represent predicted campaign ROI.
- Campaign costs, conversion rates and control-group
  results are unavailable.
- Higher recency indicates a longer time since purchase,
  not necessarily a higher probability of conversion.

RECOMMENDATION:
Use the ranking to guide initial campaign priorities.
Validate actual performance through campaign tracking,
conversion measurement and controlled experiments.

=========================================================
*/

/*
=========================================================
ANALYSIS 06: EXECUTIVE CAMPAIGN SUMMARY
=========================================================

BUSINESS OBJECTIVE:
Provide a consolidated overview of customer campaign
segments to support business and marketing decisions.

KEY PERFORMANCE INDICATORS:
1. Total Customers
2. Customer Distribution (%)
3. Historical Revenue Contribution
4. Revenue Share (%)
5. Average Revenue per Customer
6. Average Orders per Customer
7. Average Customer Recency
8. Recommended Campaign Action

KEY FINDINGS:
- Total identified customers: 4,334
- Total identified customer revenue: £8,767,752.65
- Six customer campaign segments were identified.
- VIP Retention represents 7.98% of customers
  and contributes 53.07% of identified revenue.
- Low Priority Win-Back represents 38.81% of customers
  and contributes 5.94% of identified revenue.
- Growth and Upselling represents 19.27% of customers
  and contributes 16.01% of identified revenue.

BUSINESS INTERPRETATION:
Customer groups have significantly different revenue
contributions and engagement patterns.

VIP customers represent a major historical revenue base,
while the large Low Priority Win-Back segment may require
cost-effective re-engagement strategies.

SQL TECHNIQUES USED:
- Common Table Expressions (CTEs)
- Aggregate Functions
- GROUP BY
- CASE Statements
- ROUND()
- Customer Segmentation
- Percentage Calculations

DATA VALIDATION:
- Customer count reconciled to 4,334.
- Historical revenue reconciled to £8,767,752.65.
- Customer distribution totals 100%.
- Revenue contribution totals 100%.

RECOMMENDATION:
Use the executive summary to communicate customer
segments, identify priorities and guide marketing
decisions.

Actual campaign effectiveness should be evaluated
using campaign costs, conversions and measured ROI.

=========================================================
*/