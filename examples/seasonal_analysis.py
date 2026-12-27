
import pandas as pd

# Load analysis-ready sales
sales_df = pd.read_csv(
    "data/real_world/analysis_ready_sales.csv",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string"
    },
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Extract month information
sales_df["Month"] = sales_df["InvoiceDate"].dt.month
sales_df["Month_Name"] = sales_df["InvoiceDate"].dt.month_name()

# Product-wise monthly performance
monthly_product_sales = (
    sales_df.groupby(["StockCode", "Description", "Month", "Month_Name"])
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Invoices=("InvoiceNo", "nunique")
    )
    .reset_index()
)

# Sort by revenue
monthly_product_sales = monthly_product_sales.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n--- TOP 15 PRODUCT-MONTH COMBINATIONS ---")

print(
    monthly_product_sales.head(15).to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format
        }
    )
)

# Overall monthly revenue
monthly_revenue = (
    sales_df.groupby(["Month", "Month_Name"])
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values("Month")
)

print("\n--- MONTH-WISE SALES PERFORMANCE ---")

print(
    monthly_revenue.to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format
        }
    )
)
