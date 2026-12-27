
import pandas as pd
from pathlib import Path

# Create output directory
output_folder = Path("data/real_world/exports")
output_folder.mkdir(parents=True, exist_ok=True)

# Load sales dataset
sales_df = pd.read_csv(
    "data/real_world/analysis_ready_sales.csv",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string"
    },
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# 1. Monthly sales report
sales_df["Sales_Month"] = (
    sales_df["InvoiceDate"].dt.to_period("M").astype(str)
)

monthly_report = (
    sales_df.groupby("Sales_Month")
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
)

monthly_report.to_csv(
    output_folder / "monthly_sales_report.csv",
    index=False
)

# 2. Country sales report
country_report = (
    sales_df.groupby("Country")
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

country_report.to_csv(
    output_folder / "country_sales_report.csv",
    index=False
)

# 3. Product sales report
product_report = (
    sales_df.groupby(["StockCode", "Description"])
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

product_report.to_csv(
    output_folder / "product_sales_report.csv",
    index=False
)

# 4. Overall business summary
summary = {
    "Total_Revenue": sales_df["Line_Amount"].sum(),
    "Total_Units": sales_df["Quantity"].sum(),
    "Total_Orders": sales_df["InvoiceNo"].nunique(),
    "Total_Customers": sales_df["CustomerID"].nunique(),
    "Total_Products": sales_df["StockCode"].nunique(),
    "Total_Countries": sales_df["Country"].nunique()
}

summary_df = pd.DataFrame(
    list(summary.items()),
    columns=["Metric", "Value"]
)

summary_df.to_csv(
    output_folder / "business_summary.csv",
    index=False
)

# 5. Export a readable text summary
with open(output_folder / "business_summary.txt", "w", encoding="utf-8") as file:
    file.write("BUSINESS ANALYTICS REPORT\n")
    file.write("=" * 35 + "\n\n")

    file.write(f"Total Revenue: £{summary['Total_Revenue']:,.2f}\n")
    file.write(f"Total Units: {summary['Total_Units']:,}\n")
    file.write(f"Total Orders: {summary['Total_Orders']:,}\n")
    file.write(f"Identified Customers: {summary['Total_Customers']:,}\n")
    file.write(f"Products: {summary['Total_Products']:,}\n")
    file.write(f"Countries: {summary['Total_Countries']:,}\n")

print("\n--- EXPORT COMPLETED ---")

for file_path in output_folder.iterdir():
    print(file_path.name)
