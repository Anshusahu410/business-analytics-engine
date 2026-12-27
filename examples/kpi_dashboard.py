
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

# Create year and month columns
sales_df["Year"] = sales_df["InvoiceDate"].dt.year
sales_df["Month"] = sales_df["InvoiceDate"].dt.month

# Calculate monthly KPIs
monthly_kpis = (
    sales_df.groupby(["Year", "Month"])
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique"),
        Total_Customers=("CustomerID", "nunique"),
        Total_Products=("StockCode", "nunique")
    )
    .reset_index()
)

# Calculate average order value
monthly_kpis["Average_Order_Value"] = (
    monthly_kpis["Total_Revenue"]
    / monthly_kpis["Total_Orders"]
)

# Calculate revenue per unit
monthly_kpis["Revenue_Per_Unit"] = (
    monthly_kpis["Total_Revenue"]
    / monthly_kpis["Total_Units"]
)

# Calculate month-on-month revenue growth
monthly_kpis["Revenue_Growth_Percentage"] = (
    monthly_kpis["Total_Revenue"].pct_change() * 100
)

print("\n--- MONTHLY KPI DASHBOARD DATASET ---")

print(
    monthly_kpis.to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Average_Order_Value": "{:,.2f}".format,
            "Revenue_Per_Unit": "{:.2f}".format,
            "Revenue_Growth_Percentage": "{:.2f}%".format
        }
    )
)
