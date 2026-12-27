# Business Analytics Engine

A Python-based business analytics engine that automates data ingestion, transformation, validation, financial performance calculations, AI-assisted business analysis, and report generation.

The project supports multiple data sources, including MySQL, CSV, and Excel, and generates structured business performance reports using Python and Pandas. It also integrates Google's Gemini AI to interpret calculated business metrics and provide meaningful business insights.

---

## Key Features

- **Multiple Data Sources:** Import business data from MySQL, CSV, and Excel files.
- **Data Transformation:** Convert raw transaction-level data into category-level business summaries.
- **Data Validation:** Check data quality and validate required columns and values before analysis.
- **Business Metrics:** Calculate revenue, total cost, gross profit, gross profit margin, total units sold, and product counts.
- **AI-Powered Analysis:** Use Google Gemini AI to interpret calculated business metrics and generate business insights.
- **Automated Reporting:** Generate CSV and TXT reports containing business performance results.
- **Error Handling:** Handle database, data validation, AI analysis, and reporting errors gracefully.
- **Automated Testing:** Use Pytest to test application modules and verify functionality.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Data processing and analysis |
| MySQL | Relational database |
| SQLAlchemy | Database connectivity |
| PyMySQL | MySQL driver |
| OpenPyXL | Excel file handling |
| Google Gemini API | AI-powered business interpretation |
| Python-dotenv | Environment variable management |
| Pytest | Automated testing |
| Pytest-cov | Test coverage measurement |

---

## System Architecture

The application follows a modular architecture in which each module performs a specific responsibility.

### Application Workflow

1. Select the data source: MySQL, CSV, or Excel.
2. Ingest data from the selected source.
3. Transform raw transaction data into category-level summaries when required.
4. Validate the ingested and transformed data.
5. Calculate overall business performance metrics.
6. Send calculated metrics to Gemini AI for business interpretation.
7. Generate CSV and TXT reports.
8. Handle errors without unnecessarily interrupting the reporting workflow.

### Architecture Diagram

```text
                 BUSINESS ANALYTICS ENGINE
                           |
                           v
                  Select Data Source
                           |
              +------------+------------+
              |            |            |
              v            v            v
            MySQL         CSV          Excel
              |            |            |
              +------------+------------+
                           |
                           v
                     Data Ingestion
                           |
                           v
                  Data Transformation
                           |
                           v
                    Data Validation
                           |
                           v
                Business Metrics Engine
                           |
                           v
                  Overall Performance
                           |
                           v
                     Gemini AI
                  Business Analysis
                           |
                           v
                   Report Generation
                           |
                    +------+------+
                    |             |
                    v             v
                  CSV           TXT
                    |             |
                    +------+------+
                           |
                           v
                    Final Reports
```

**Important:** Financial metrics are calculated by Python, not by AI. Gemini receives the calculated results and provides business interpretation and insights.

---

## Project Structure

```text
business-analytics-engine/
|
|-- data/
|   |-- sales.csv
|   |-- sales.xlsx
|
|-- examples/
|   |-- create_sales_csv.py
|   |-- create_sales_excel.py
|   |-- gemini_api_demo.py
|   |-- gemini_business_analysis.py
|   |-- manual_ingestion_demo.py
|   |-- manual_ingestion_errors.py
|   |-- read_Sales.py
|   |-- read_sales_excel.py
|
|-- tests/
|   |-- test_ai_analysis.py
|   |-- test_business_metrics.py
|   |-- test_data_ingestion.py
|   |-- test_data_source_selection.py
|   |-- test_database.py
|   |-- test_file_transformation.py
|   |-- test_main.py
|   |-- test_reporting.py
|   |-- test_validation.py
|
|-- ai_analysis.py
|-- business_metrics.py
|-- config.py
|-- data_ingestion.py
|-- database.py
|-- main.py
|-- reporting.py
|-- validation.py
|
|-- .gitignore
|-- README.md
|-- requirements.txt
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/business-analytics-engine.git
cd business-analytics-engine
```

Replace `your-username` with your GitHub username after publishing the repository.

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file in the project's root directory.

Add the following configuration:

```env
DATA_SOURCE=mysql

MYSQL_HOST=127.0.0.1
MYSQL_PORT=3307
MYSQL_USER=root
MYSQL_DATABASE=ecommerce_analytics
MYSQL_PASSWORD=your_mysql_password

GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your actual credentials.

### Configuration Details

| Variable | Description |
|---|---|
| `DATA_SOURCE` | Selects the data source: mysql, csv, or excel |
| `MYSQL_HOST` | MySQL server hostname |
| `MYSQL_PORT` | MySQL server port |
| `MYSQL_USER` | MySQL username |
| `MYSQL_DATABASE` | Database name |
| `MYSQL_PASSWORD` | MySQL password |
| `GEMINI_API_KEY` | Google Gemini API key |

**Note:**
- MySQL credentials are required only when `DATA_SOURCE=mysql`.
- CSV and Excel modes do not require MySQL credentials.
- A Gemini API key is required for AI-assisted analysis.
- Never upload your `.env` file or API keys to GitHub.

---

## Running the Application

After configuring the environment variables and installing the dependencies, execute:

```bash
python main.py
```

The application will follow the configured data source, process the business data, calculate performance metrics, perform AI-assisted analysis, and generate reports.

---

## Business Metrics

The analytics engine calculates important business performance indicators, including:

| Metric | Description |
|---|---|
| Total Products | Number of distinct products |
| Total Units | Total quantity of products sold |
| Total Revenue | Sum of sales revenue |
| Total Cost | Sum of product costs |
| Gross Profit | Revenue minus total cost |
| Gross Profit Margin | Gross profit as a percentage of revenue |

**Formulas:**

Gross Profit:

```text
Gross Profit = Total Revenue - Total Cost
```

Gross Profit Margin:

```text
Gross Profit Margin = (Gross Profit / Total Revenue) * 100
```

These financial calculations are performed programmatically to ensure consistency and accuracy.

---

## AI-Powered Business Analysis

The project integrates Google's Gemini API to generate business insights from calculated performance metrics.

The AI analysis can help interpret:

- Overall business performance.
- Revenue and profitability trends.
- Category-level performance.
- Potential business risks.
- Areas that may require management attention.
- Opportunities for business improvement.

The AI component is designed to interpret existing calculations rather than independently calculate financial metrics.

If AI analysis fails, the application is designed to handle the error gracefully so that the remaining reporting workflow can continue.

---

## Automated Reporting

The reporting module generates structured output files containing business performance information.

Supported report formats:

- **CSV:** Structured data for further analysis in Excel, Pandas, or Power BI.
- **TXT:** Readable business performance summaries and AI-generated insights.

Generated reports are stored in the `reports/` directory.

This directory contains application-generated files and is excluded from Git tracking.

---

## Testing

The project uses Pytest for automated testing.

### Run the Complete Test Suite

```bash
python -m pytest -v
```

### Run Tests with Code Coverage

```bash
python -m pytest --cov=. --cov-report=term-missing
```

### Test Coverage

The test suite contains 36 automated tests covering:

- Database operations
- Data ingestion
- Data transformation
- Data source selection
- Data validation
- Business metrics calculations
- AI analysis
- Report generation
- Application workflow

### Latest Test Results

- **Tests passed:** 36
- **Overall code coverage:** 98%

The test suite helps verify the reliability of individual modules and the overall application workflow.

---

## Future Improvements

Potential enhancements for future versions include:

- Interactive business dashboards using Power BI.
- Advanced SQL-based business analytics.
- Automated report scheduling.
- More advanced AI-generated business recommendations.
- Data visualization and trend analysis.
- Support for additional data sources.
- AI-assisted analytical workflows and automation.

---

## Author

**Anshu**

A learning and portfolio project focused on Python, Data Analytics, database integration, business intelligence, and AI-powered automation.

---

## License

This project is currently intended for educational and portfolio purposes.