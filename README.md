# Business Analytics Engine

An end-to-end business analytics project combining Python, MySQL, SQL, Power BI and AI-assisted business intelligence.

The project automates business data ingestion, transformation, validation, financial performance calculations, AI-assisted interpretation and report generation. It also includes a real-world Online Retail case study covering sales performance, product analytics, customer segmentation and campaign prioritisation.

The project supports three analytical workflows:

1. **Business Analytics:** Analyse business performance using MySQL, CSV or Excel data.
2. **Online Retail Analytics with Python:** Analyse real-world retail transactions, sales trends, product performance and customer behaviour.
3. **Online Retail Analytics with SQL:** Perform business-focused analysis using MySQL 8.0, including data quality, monthly performance, customer segmentation and campaign prioritisation.

Built using Python, Pandas, NumPy, MySQL, SQLAlchemy, Power BI and Google's Gemini API.

---

## Key Features

### Business Analytics

- Multiple data sources: MySQL, CSV and Excel.
- Data ingestion and transformation.
- Data quality validation.
- Revenue, cost, gross profit and gross profit margin calculations.
- AI-assisted business analysis using Google Gemini.
- Automated CSV and TXT report generation.
- Database connection management and error handling.

### Online Retail Analytics

- Real-world transaction analysis using the UCI Online Retail dataset.
- Data cleaning and transaction classification.
- Monthly revenue and sales performance.
- Product-level revenue, sales volume and contribution analysis.
- Customer-level purchasing behaviour.
- Customer value segmentation.
- Purchase frequency segmentation.
- Automated export of five analytical CSV reports.

### SQL Business Analytics

- MySQL 8.0 database integration.
- Transaction data quality and duplicate analysis.
- Monthly sales performance analysis.
- Monthly customer performance analysis.
- Customer recency analysis.
- Customer value, frequency and recency segmentation.
- Customer retention and campaign prioritisation.
- Campaign effectiveness analysis.
- Exploratory campaign opportunity ranking.
- Executive campaign summary.

### Engineering and Reliability

- Modular Python architecture.
- Logging and exception handling.
- Automated testing with Pytest.
- Unit tests for business logic, validation, reporting and pipeline execution.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| MySQL 8.0 | Relational database and SQL analytics |
| SQL | Business analysis and data querying |
| SQLAlchemy | Database connectivity |
| PyMySQL | MySQL driver |
| OpenPyXL | Excel file handling |
| Power BI | Interactive business intelligence dashboards |
| Google Gemini API | AI-assisted business interpretation |
| Python-dotenv | Environment variable management |
| Pytest | Automated testing |
| Pytest-cov | Test coverage measurement |

---

## System Architecture

The application uses a modular architecture with multiple analytical workflows.

### 1. Business Analytics Workflow

1. Select a data source: MySQL, CSV or Excel.
2. Ingest business data.
3. Transform transaction-level data when required.
4. Validate data quality.
5. Calculate business performance metrics.
6. Generate AI-assisted business interpretation when available.
7. Export CSV and TXT reports.

### 2. Online Retail Analytics with Python

1. Load the prepared Online Retail dataset.
2. Validate transaction data.
3. Calculate monthly performance.
4. Calculate product performance.
5. Calculate customer performance.
6. Segment customers by value and purchase frequency.
7. Export analytical reports.

### 3. Online Retail Analytics with SQL

1. Import prepared retail transaction data into MySQL.
2. Investigate potential duplicate transaction records.
3. Analyse monthly sales and customer performance.
4. Calculate customer recency.
5. Segment customers using value, frequency and recency.
6. Identify customer retention and reactivation opportunities.
7. Evaluate and rank campaign segments.
8. Generate an executive campaign summary.

**Important:** Financial calculations are performed programmatically. AI is used for interpretation, not as a replacement for calculated metrics.

---

## Project Structure

```text
business-analytics-engine/
│
├── archive/
│
├── assets/
│   └── images/
│       ├── executive-overview.png
│       └── customer-insights.png
│
├── data/
│   ├── sales.csv
│   ├── sales.xlsx
│   └── real_world/
│       ├── Online_Retail.xlsx
│       ├── clean_transactions.csv
│       ├── analysis_ready_sales.csv
│       └── exports/
│
├── examples/
│   ├── clean_online_retail.py
│   ├── classify_online_retail.py
│   └── ...
│
├── reports/
│
├── sql/
│   ├── 02_duplicate_data_quality_analysis.sql
│   ├── 03_monthly_customer_performance.sql
│   ├── 03_monthly_sales_performance.sql
│   ├── 04_customer_recency_analysis.sql
│   ├── 05_customer_value_frequency_recency.sql
│   ├── 06_customer_retention_priority.sql
│   ├── 07_customer_campaign_list.sql
│   ├── 08_campaign_effectiveness.sql
│   ├── 09_campaign_opportunity_ranking.sql
│   ├── 10_executive_campaign_summary.sql
│   └── 10_sql_portfolio_documentation.sql
│
├── tests/
│   ├── test_ai_analysis.py
│   ├── test_business_metrics.py
│   ├── test_cli.py
│   ├── test_database.py
│   ├── test_data_ingestion.py
│   ├── test_data_source_selection.py
│   ├── test_file_transformation.py
│   ├── test_main.py
│   ├── test_reporting.py
│   ├── test_retail_analysis.py
│   ├── test_retail_pipeline.py
│   ├── test_retail_reporting.py
│   ├── test_retail_validation.py
│   └── test_validation.py
│
├── ai_analysis.py
├── business_metrics.py
├── cli.py
├── config.py
├── database.py
├── data_ingestion.py
├── import_retail_to_mysql.py
├── main.py
├── reporting.py
├── retail_analysis.py
├── retail_pipeline.py
├── retail_reporting.py
├── retail_validation.py
├── validation.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

*Note: The actual dataset, generated exports, environment variables and other local files are excluded from version control where appropriate.*

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Anshusahu410/business-analytics-engine.git
cd business-analytics-engine
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it using Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file in the project root.

Example configuration:

```env
DATA_SOURCE=excel

MYSQL_HOST=127.0.0.1
MYSQL_PORT=3307
MYSQL_USER=root
MYSQL_DATABASE=ecommerce_analytics
MYSQL_PASSWORD=your_mysql_password

GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your own credentials.

| Variable | Description |
|---|---|
| `DATA_SOURCE` | Business workflow data source: mysql, csv or excel |
| `MYSQL_HOST` | MySQL server hostname |
| `MYSQL_PORT` | MySQL server port |
| `MYSQL_USER` | MySQL username |
| `MYSQL_DATABASE` | Database name |
| `MYSQL_PASSWORD` | MySQL password |
| `GEMINI_API_KEY` | Google Gemini API key |

**Security:** Never commit `.env`, database passwords or API keys to GitHub.

---

## Running the Application

The application supports two Python execution modes.

### Business Analytics Mode

Run the default workflow:

```bash
python main.py
```

Or explicitly select business mode:

```bash
python main.py --mode business
```

The application uses the configured data source and generates business performance reports.

### Online Retail Analytics Mode

```bash
python main.py --mode retail
```

This executes the Online Retail analysis pipeline.

The prepared dataset is expected at:

```text
data/real_world/analysis_ready_sales.csv
```

The raw dataset and prepared files are not included in the Git repository. Obtain the dataset from the UCI Machine Learning Repository and follow the project's data preparation workflow before running retail mode.

### Preparing the Online Retail Dataset

**1. Download the original dataset**

Download the Online Retail dataset from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online+retail).

Place the downloaded Excel file at:

```text
data/real_world/Online_Retail.xlsx
```

**2. Run the data preparation script**

```bash
python examples/clean_online_retail.py
```

The preparation workflow:

- Preserves the original dataset and creates a working copy.
- Standardises text fields.
- Investigates missing values and duplicate records.
- Classifies transactions into regular merchandise, cancellations, financial adjustments, zero-price transactions and other categories.
- Calculates transaction-level line amounts.
- Filters valid regular merchandise transactions with positive quantities and prices.
- Performs data quality checks on the prepared dataset.

**3. Generated datasets**

| File | Purpose |
|---|---|
| `data/real_world/clean_transactions.csv` | Cleaned and classified transaction records |
| `data/real_world/analysis_ready_sales.csv` | Filtered dataset used for retail analysis |

**4. Run the retail analytics pipeline**

```bash
python main.py --mode retail
```

The pipeline validates the prepared dataset, calculates monthly, product and customer performance, and exports five analytical reports.

### Command-Line Help

```bash
python main.py --help
```

---

## Real-World Case Study: Online Retail Analytics

### Dataset

**Source:** UCI Machine Learning Repository – Online Retail Dataset.

The dataset contains transactions from a UK-based online retailer between December 2010 and December 2011.

It includes:

- Invoice number
- Product code
- Product description
- Quantity
- Invoice date
- Unit price
- Customer ID
- Country

### Data Preparation

The retail analysis uses a prepared dataset containing valid, positive-quantity, positive-price regular merchandise transactions.

| Metric | Result |
|---|---:|
| Original dataset records | 541,909 |
| Records analysed | 527,937 |
| Total units sold | 5,577,282 |
| Total revenue | £10,290,297.53 |
| Total invoices | 19,779 |
| Identified customers | 4,334 |

### Monthly Performance Analysis

The monthly analysis calculates:

- Monthly revenue
- Units sold
- Number of invoices
- Identified customers
- Products sold
- Average order value
- Revenue per unit
- Month-over-month revenue growth

**Key findings:**

- November 2011 recorded the highest monthly revenue of £1,458,895.53.
- November also recorded the highest monthly order volume.
- November's average order value was £530.31.
- November's strong revenue performance was associated with higher order volume and units sold rather than an increase in average order value.

### Product Performance Analysis

The product analysis calculates:

- Total revenue by product
- Units sold
- Number of orders
- Average selling price
- Revenue contribution percentage
- Product revenue ranking

### Customer Performance Analysis

Customer analysis includes:

- Total customer revenue
- Number of orders
- Units purchased
- First and last purchase dates
- Average order value
- Customer recency
- Repeat versus one-time purchasing behaviour
- Revenue ranking

**Key findings:**

- 4,334 customers had identifiable CustomerIDs.
- 65.27% were repeat customers.
- Repeat customers contributed 92.82% of identified-customer revenue.

### Customer Value Segmentation

Customers are classified using their revenue ranking.

| Segment | Customers | Revenue Share |
|---|---:|---:|
| High Value | 433 | 61.31% |
| Medium Value | 1,734 | 30.82% |
| Low Value | 2,167 | 7.87% |

**Business insight:** The top 10% of identified customers contribute approximately 61.31% of identified-customer revenue. Customer retention and loyalty strategies may therefore deserve particular attention.

*Note: This is the Python segmentation output. The SQL analysis uses its own documented ranking implementation, so segment boundaries can differ slightly.*

### Purchase Frequency Segmentation

| Segment | Customers | Revenue Share |
|---|---:|---:|
| One-Time | 1,505 | 7.18% |
| Occasional | 1,964 | 26.74% |
| Regular | 771 | 35.96% |
| Frequent | 94 | 30.12% |

**Business insight:** Although frequent customers represent a relatively small group, they contribute approximately 30.12% of identified-customer revenue.

---

## MySQL Business Analytics

The SQL analysis uses **MySQL 8.0** and the `online_retail_analytics` database.

The main analytical table is:

```text
retail_transactions
```

The prepared table contains 527,937 transaction records.

### SQL Analysis Areas

**1. Duplicate Data Quality Analysis**

- Identifies repeated invoice-product combinations.
- Investigates exact matching transaction records.
- Calculates potential duplicate groups and excess occurrences.
- Estimates potential revenue impact.

Key findings:

| Metric | Result |
|---|---:|
| Potential duplicate groups | 4,841 |
| Potential excess occurrences | 5,221 |
| Invoices containing duplicate groups | 1,906 |
| Potential excess revenue | £24,213.74 |
| Potential excess row percentage | 0.99% |
| Potential revenue impact | 0.24% |

Identical transaction attributes do not prove that records are erroneous. Potential duplicates are investigated rather than automatically deleted.

**2. Monthly Sales Performance**

Analyses monthly revenue, units sold, order volume, average order value and month-over-month growth.

Key findings:

- November 2011 was the highest-revenue month.
- Revenue reached £1,458,895.53.
- November recorded 2,751 orders.
- Average order value was £530.31.

**3. Monthly Customer Performance**

Evaluates active customers, monthly customer growth and purchasing behaviour.

Key findings:

- November 2011 recorded 1,660 active customers.
- Repeat customers represented 65.27% of identified customers.
- Repeat customers contributed 92.82% of identified-customer revenue.

**4. Customer Recency Analysis**

Calculates days since each customer's most recent purchase using the latest transaction date in the dataset.

Customer recency categories:

- Active: 0–30 days.
- At Risk: 31–90 days.
- Inactive: 91–180 days.
- Dormant: More than 180 days.

**5. Customer Value, Frequency and Recency Segmentation**

Combines three customer dimensions to identify different purchasing and engagement patterns:

- Customer value
- Purchase frequency
- Customer recency

The segmentation supports more targeted customer retention and reactivation strategies.

**6. Customer Retention and Campaign Prioritisation**

Customers are assigned to six analytical campaign categories:

- VIP Retention
- High Priority Reactivation
- Medium Priority Reactivation
- Growth and Upselling
- Low-Cost Engagement
- Low Priority Win-Back

### Campaign Summary

| Campaign | Customers | Customer Share | Revenue Share |
|---|---:|---:|---:|
| VIP Retention | 346 | 7.98% | 53.07% |
| High Priority Reactivation | 88 | 2.03% | 8.28% |
| Medium Priority Reactivation | 898 | 20.72% | 14.77% |
| Growth and Upselling | 835 | 19.27% | 16.01% |
| Low-Cost Engagement | 485 | 11.19% | 1.93% |
| Low Priority Win-Back | 1,682 | 38.81% | 5.94% |

**Business insight:** VIP customers represent a relatively small customer group but contribute the largest share of historical identified-customer revenue.

**7. Campaign Effectiveness Analysis**

Evaluates campaign segments using:

- Customer count
- Average revenue per customer
- Average orders per customer
- Average customer recency
- Historical revenue contribution

**8. Campaign Opportunity Ranking**

Uses an exploratory weighted scoring methodology:

- Revenue contribution: 50%
- Customer count: 25%
- Average recency: 25%

Medium Priority Reactivation ranked first under this scoring methodology.

The ranking is an exploratory prioritisation measure, not a prediction of campaign ROI. VIP Retention remains strategically important because of its substantial historical revenue contribution.

**9. Executive Campaign Summary**

Consolidates customer campaign segments using:

- Customer count
- Customer distribution
- Historical revenue contribution
- Average revenue per customer
- Average orders per customer
- Average customer recency
- Recommended campaign action

### SQL Concepts Applied

- Aggregate functions
- GROUP BY and HAVING
- Common Table Expressions (CTEs)
- Window functions
- LAG()
- RANK() and PERCENT_RANK()
- ROW_NUMBER()
- CASE statements
- Date functions
- DATEDIFF()
- Subqueries
- Percentage calculations
- Customer segmentation

---

## Power BI Dashboard

The project includes an interactive Power BI dashboard built using the prepared Online Retail dataset. It provides an overview of business performance and deeper insights into customer behaviour.

### 1. Executive Overview

Provides a high-level view of revenue, orders, products and monthly business performance.

![Executive Overview](assets/images/executive-overview.png)

### 2. Customer Insights

Explores customer purchase frequency, value segments, recency, revenue contribution and customer-level purchasing behaviour.

![Customer Insights](assets/images/customer-insights.png)

---

## Generated Retail Reports

The Python retail pipeline generates five CSV files in:

```text
data/real_world/exports/
```

| Report | Contents |
|---|---|
| `retail_monthly_performance.csv` | Monthly sales performance |
| `retail_product_performance.csv` | Product-level performance |
| `retail_customer_performance.csv` | Customer-level analytics |
| `retail_customer_value_summary.csv` | Customer value segments |
| `retail_customer_frequency_summary.csv` | Purchase frequency segments |

---

## Analytical Considerations and Limitations

- The dataset is historical and should not be interpreted as a representation of current retail performance.
- December 2011 contains only partial-month data (1–9 December), so its figures should not be compared with complete months without adjustment.
- CustomerID is missing in 131,464 transactions. These transactions remain in overall sales analysis but are excluded from customer-level segmentation.
- Customer-level analysis covers identified customers only.
- Customer value and frequency segments are exploratory, rank-based classifications rather than universal industry standards.
- Repeat purchasing refers to the observed historical period, not formal cohort retention.
- Identical transaction records may represent genuine repeated transaction lines. Potential duplicates should be investigated before any deletion.
- The dataset does not contain product cost information. Therefore, gross profit and gross profit margin cannot be calculated for this retail case study.
- Campaign rankings are exploratory recommendations, not actual campaign performance or ROI measurements.
- Campaign costs, conversion rates and control-group results are unavailable.

---

## Business Metrics

The original business analytics workflow calculates:

| Metric | Formula |
|---|---|
| Total Revenue | Sum of sales revenue |
| Total Cost | Sum of product costs |
| Gross Profit | Revenue − Total Cost |
| Gross Profit Margin | (Gross Profit / Revenue) × 100 |
| Total Units | Sum of quantities sold |
| Total Products | Count of distinct products |

These metrics are calculated programmatically to ensure consistency and accuracy.

---

## AI-Powered Business Analysis

The project integrates Google's Gemini API to interpret calculated business metrics.

AI-assisted analysis can help identify:

- Overall business performance
- Revenue and profitability trends
- Category-level performance
- Potential business risks
- Areas requiring management attention
- Opportunities for improvement

The AI component interprets existing calculations rather than independently calculating financial metrics.

If AI analysis fails, the application is designed to continue the remaining reporting workflow where possible.

---

## Automated Reporting

The business workflow generates CSV and TXT reports in the `reports/` directory.

The retail workflow generates five analytical CSV reports in `data/real_world/exports/`.

These outputs can be used for further analysis in Excel, Pandas or Power BI.

---

## Testing

The project uses Pytest to validate application functionality.

### Run the Complete Test Suite

```bash
python -m pytest -v
```

### Run Tests with Code Coverage

```bash
python -m pytest --cov=. --cov-report=term-missing
```

### Latest Test Results

| Metric | Result |
|---|---:|
| Total tests | 71 |
| Passed | 71 |
| Failed | 0 |

The test suite covers:

- Database operations
- Data ingestion and transformation
- Data source selection
- Business metrics
- Data validation
- AI analysis
- Reporting
- Retail analysis
- Customer segmentation
- Retail pipeline execution

---

## Future Improvements

- Advanced SQL-based business analytics and optimisation.
- Automated report scheduling and delivery.
- Expanded AI-assisted analytical workflows.
- Customer cohort analysis and long-term retention measurement.
- Integration of additional business intelligence metrics.
- Enhanced interactive reporting and dashboard capabilities.
- Actual campaign tracking and ROI measurement.

---

## Author

**Anshu Sahu**

GitHub: [Anshusahu410](https://github.com/Anshusahu410)

A learning and portfolio project focused on Python, SQL, Data Analytics, database integration, business intelligence, software testing and AI-assisted automation.

---

## License

This project is currently intended for educational and portfolio purposes.