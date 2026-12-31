# Business Analytics Engine

A Python-based business analytics engine that automates data ingestion,
transformation, validation, financial performance calculations,
AI-assisted business analysis, and report generation.

The project supports two analytical workflows:

1.  **Business Analytics:** Analyse business performance using MySQL,
    CSV, or Excel data.
2.  **Online Retail Analytics:** Analyse real-world retail transactions,
    monthly performance, product performance, customer value, and
    purchase frequency.

Built using Python, Pandas, SQLAlchemy, and Google's Gemini API, this
project demonstrates practical data analytics, software engineering,
automated testing, and AI-assisted business intelligence.

------------------------------------------------------------------------

## Key Features

### Business Analytics

-   Multiple data sources: MySQL, CSV, and Excel.
-   Data ingestion and transformation.
-   Data quality validation.
-   Revenue, cost, gross profit, and gross profit margin calculations.
-   AI-assisted business analysis using Google Gemini.
-   Automated CSV and TXT report generation.
-   Database connection management and error handling.

### Online Retail Analytics

-   Real-world transaction analysis using the UCI Online Retail dataset.
-   Data cleaning and transaction classification.
-   Monthly revenue and sales performance.
-   Product-level revenue, sales volume, and contribution analysis.
-   Customer-level purchasing behaviour.
-   Customer value segmentation.
-   Purchase frequency segmentation.
-   Automated export of five analytical CSV reports.

### Engineering and Reliability

-   Modular Python architecture.
-   Logging and exception handling.
-   Automated testing with Pytest.
-   Unit tests for business logic, validation, reporting, and pipeline
    execution.

------------------------------------------------------------------------

## Technology Stack

  Technology          Purpose
  ------------------- -------------------------------------
  Python              Core application development
  Pandas              Data processing and analysis
  NumPy               Numerical operations
  MySQL               Relational database
  SQLAlchemy          Database connectivity
  PyMySQL             MySQL driver
  OpenPyXL            Excel file handling
  Google Gemini API   AI-assisted business interpretation
  Python-dotenv       Environment variable management
  Pytest              Automated testing
  Pytest-cov          Test coverage measurement

------------------------------------------------------------------------

## System Architecture

The application uses a modular architecture with two independent
execution modes.

### 1. Business Analytics Workflow

1.  Select a data source: MySQL, CSV, or Excel.
2.  Ingest business data.
3.  Transform transaction-level data when required.
4.  Validate data quality.
5.  Calculate business performance metrics.
6.  Generate AI-assisted business interpretation when available.
7.  Export CSV and TXT reports.

### 2. Online Retail Analytics Workflow

1.  Load the prepared Online Retail dataset.
2.  Validate transaction data.
3.  Calculate monthly performance.
4.  Calculate product performance.
5.  Calculate customer performance.
6.  Segment customers by value and purchase frequency.
7.  Export analytical reports.

**Important:** Financial calculations are performed programmatically. AI
is used for interpretation, not as a replacement for calculated metrics.

------------------------------------------------------------------------

## Project Structure

``` text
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

*Note: The actual dataset, generated exports, environment variables, and
other local files are excluded from version control where appropriate.*

------------------------------------------------------------------------

## Installation and Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/Anshusahu410/business-analytics-engine.git
cd business-analytics-engine
```

### 2. Create a Virtual Environment

``` bash
python -m venv venv
```

Activate it using Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## Environment Configuration

Create a `.env` file in the project root.

Example configuration:

``` env
DATA_SOURCE=excel

MYSQL_HOST=127.0.0.1
MYSQL_PORT=3307
MYSQL_USER=root
MYSQL_DATABASE=ecommerce_analytics
MYSQL_PASSWORD=your_mysql_password

GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your own credentials.

  Variable           Description
  ------------------ -----------------------------------------------------
  `DATA_SOURCE`      Business workflow data source: mysql, csv, or excel
  `MYSQL_HOST`       MySQL server hostname
  `MYSQL_PORT`       MySQL server port
  `MYSQL_USER`       MySQL username
  `MYSQL_DATABASE`   Database name
  `MYSQL_PASSWORD`   MySQL password
  `GEMINI_API_KEY`   Google Gemini API key

**Security:** Never commit `.env`, database passwords, or API keys to
GitHub.

------------------------------------------------------------------------

## Running the Application

The application supports two execution modes.

### Business Analytics Mode

Run the default workflow:

``` bash
python main.py
```

Or explicitly select business mode:

``` bash
python main.py --mode business
```

The application uses the configured data source and generates business
performance reports.

### Online Retail Analytics Mode

``` bash
python main.py --mode retail
```

This executes the Online Retail analysis pipeline.

The prepared dataset is expected at:

``` text
data/real_world/analysis_ready_sales.csv
```

The raw dataset and prepared files are not included in the Git
repository. Obtain the dataset from the UCI Machine Learning Repository
and follow the project's data preparation workflow before running retail
mode.

### Preparing the Online Retail Dataset

Before running the retail analytics pipeline, prepare the dataset using
the following steps.

**1. Download the original dataset**

Download the Online Retail dataset from the [UCI Machine Learning
Repository](https://archive.ics.uci.edu/dataset/352/online+retail).

Place the downloaded Excel file at:

``` text
data/real_world/Online_Retail.xlsx
```

**2. Run the data preparation script**

From the project root, execute:

``` bash
python examples/clean_online_retail.py
```

The preparation workflow:

-   Preserves the original dataset and creates a working copy.
-   Standardises text fields.
-   Investigates missing values and duplicate records.
-   Classifies transactions into regular merchandise, cancellations,
    financial adjustments, zero-price transactions, and other
    categories.
-   Calculates transaction-level line amounts.
-   Filters valid regular merchandise transactions with positive
    quantities and prices.
-   Performs data quality checks on the prepared dataset.

**3. Generated datasets**

The script saves two CSV files:

  --------------------------------------------------------------------------------
  File                                         Purpose
  -------------------------------------------- -----------------------------------
  `data/real_world/clean_transactions.csv`     Cleaned and classified transaction
                                               records

  `data/real_world/analysis_ready_sales.csv`   Filtered dataset used for retail
                                               analysis
  --------------------------------------------------------------------------------

**4. Run the retail analytics pipeline**

Once preparation is complete:

``` bash
python main.py --mode retail
```

The pipeline validates the prepared dataset, calculates monthly,
product, and customer performance, and exports five analytical reports.

**Note:** The raw Excel dataset and generated CSV files are excluded
from version control. They must be prepared locally before running the
retail workflow.

### Command-Line Help

``` bash
python main.py --help
```

------------------------------------------------------------------------

## Real-World Case Study: Online Retail Analytics

### Dataset

**Source:** UCI Machine Learning Repository -- Online Retail Dataset.

The dataset contains transactions from a UK-based online retailer
between December 2010 and December 2011.

It includes transaction details such as:

-   Invoice number
-   Product code
-   Product description
-   Quantity
-   Invoice date
-   Unit price
-   Customer ID
-   Country

### Data Preparation

The retail analysis uses a prepared dataset containing valid,
positive-quantity, positive-price regular merchandise transactions.

The prepared analytical dataset contains:

  Metric                           Result
  ---------------------- ----------------
  Records analysed                527,937
  Total units sold              5,577,282
  Total revenue            £10,290,297.53
  Total invoices                   19,779
  Identified customers              4,334

### Monthly Performance Analysis

The monthly analysis calculates:

-   Monthly revenue
-   Units sold
-   Number of invoices
-   Identified customers
-   Products sold
-   Average order value
-   Revenue per unit
-   Month-over-month revenue growth

### Product Performance Analysis

The product analysis calculates:

-   Total revenue by product
-   Units sold
-   Number of orders
-   Average selling price
-   Revenue contribution percentage
-   Product revenue ranking

### Customer Performance Analysis

Customer analysis includes:

-   Total customer revenue
-   Number of orders
-   Units purchased
-   First and last purchase dates
-   Average order value
-   Customer recency
-   Repeat versus one-time purchasing behaviour
-   Revenue ranking

### Customer Value Segmentation

Customers are classified using their revenue ranking.

  Segment          Customers   Revenue Share
  -------------- ----------- ---------------
  High Value             433          61.31%
  Medium Value         1,734          30.82%
  Low Value            2,167           7.87%

**Business insight:** The top 10% of identified customers contribute
approximately 61.31% of identified-customer revenue. Customer retention
and loyalty strategies may therefore deserve particular attention.

### Purchase Frequency Segmentation

  Segment        Customers   Revenue Share
  ------------ ----------- ---------------
  One-Time           1,505           7.18%
  Occasional         1,964          26.74%
  Regular              771          35.96%
  Frequent              94          30.12%

**Business insight:** Although frequent customers represent a relatively
small group, they contribute approximately 30.12% of identified-customer
revenue.

------------------------------------------------------------------------

## Power BI Dashboard

The project includes an interactive Power BI dashboard built using the
prepared Online Retail dataset. It provides an overview of business
performance and deeper insights into customer behaviour.

### 1. Executive Overview

Provides a high-level view of revenue, orders, products, and monthly
business performance.

![Executive Overview](assets/images/executive-overview.png)

### 2. Customer Insights

Explores customer purchase frequency, value segments, recency, revenue
contribution, and customer-level purchasing behaviour.

![Customer Insights](assets/images/customer-insights.png)

------------------------------------------------------------------------

## Generated Retail Reports

The retail pipeline generates five CSV files in:

``` text
data/real_world/exports/
```

  -----------------------------------------------------------------------------
  Report                                    Contents
  ----------------------------------------- -----------------------------------
  `retail_monthly_performance.csv`          Monthly sales performance

  `retail_product_performance.csv`          Product-level performance

  `retail_customer_performance.csv`         Customer-level analytics

  `retail_customer_value_summary.csv`       Customer value segments

  `retail_customer_frequency_summary.csv`   Purchase frequency segments
  -----------------------------------------------------------------------------

------------------------------------------------------------------------

## Analytical Considerations and Limitations

-   The dataset is historical and should not be interpreted as a
    representation of current retail performance.
-   December 2011 contains only partial-month data (1--9 December), so
    its figures should not be compared with complete months without
    adjustment.
-   CustomerID is missing in 131,464 transactions. These transactions
    remain in overall sales analysis but are excluded from
    customer-level segmentation.
-   Customer-level analysis covers identified customers only.
-   The customer value and frequency segments are exploratory,
    rank-based classifications rather than universal industry standards.
-   Repeat purchasing refers to the observed historical period, not
    formal cohort retention.
-   The dataset does not contain product cost information. Therefore,
    gross profit and gross profit margin cannot be calculated for this
    retail case study.

------------------------------------------------------------------------

## Business Metrics

The original business analytics workflow calculates:

  Metric                Formula
  --------------------- --------------------------------
  Total Revenue         Sum of sales revenue
  Total Cost            Sum of product costs
  Gross Profit          Revenue − Total Cost
  Gross Profit Margin   (Gross Profit / Revenue) × 100
  Total Units           Sum of quantities sold
  Total Products        Count of distinct products

These metrics are calculated programmatically to ensure consistency and
accuracy.

------------------------------------------------------------------------

## AI-Powered Business Analysis

The project integrates Google's Gemini API to interpret calculated
business metrics.

AI-assisted analysis can help identify:

-   Overall business performance
-   Revenue and profitability trends
-   Category-level performance
-   Potential business risks
-   Areas requiring management attention
-   Opportunities for improvement

The AI component interprets existing calculations rather than
independently calculating financial metrics.

If AI analysis fails, the application is designed to continue the
remaining reporting workflow where possible.

------------------------------------------------------------------------

## Automated Reporting

The business workflow generates CSV and TXT reports in the `reports/`
directory.

The retail workflow generates five analytical CSV reports in
`data/real_world/exports/`.

These outputs can be used for further analysis in Excel, Pandas, or
Power BI.

------------------------------------------------------------------------

## Testing

The project uses Pytest to validate application functionality.

### Run the Complete Test Suite

``` bash
python -m pytest -v
```

### Run Tests with Code Coverage

``` bash
python -m pytest --cov=. --cov-report=term-missing
```

### Latest Test Results

  Metric          Result
  ------------- --------
  Total tests         71
  Passed              71
  Failed               0

The test suite covers:

-   Database operations
-   Data ingestion and transformation
-   Data source selection
-   Business metrics
-   Data validation
-   AI analysis
-   Reporting
-   Retail analysis
-   Customer segmentation
-   Retail pipeline execution

------------------------------------------------------------------------

## Future Improvements

-   Advanced SQL-based business analytics and optimisation.
-   Automated report scheduling and delivery.
-   Expanded AI-assisted analytical workflows.
-   Customer cohort analysis and long-term retention measurement.
-   Integration of additional business intelligence metrics.
-   Enhanced interactive reporting and dashboard capabilities.

------------------------------------------------------------------------

## Author

**Anshu**

GitHub: [Anshusahu410](https://github.com/Anshusahu410)

A learning and portfolio project focused on Python, Data Analytics,
database integration, business intelligence, software testing, and
AI-assisted automation.

------------------------------------------------------------------------

## License

This project is currently intended for educational and portfolio
purposes.
