
import pandas as pd

# Load cached sales dataset
sales_df = pd.read_csv(
    "data/real_world/analysis_ready_sales.csv",
    dtype={"InvoiceNo": "string", "StockCode": "string"},
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Country-wise sales analysis
country_performance = (
    sales_df.groupby("Country")
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique"),
        Total_Customers=("CustomerID", "nunique")
    )
    .reset_index()
)

# Calculate revenue contribution
total_revenue = country_performance["Total_Revenue"].sum()

country_performance["Revenue_Contribution"] = (
    country_performance["Total_Revenue"] / total_revenue
) * 100

# Sort by revenue
country_performance = country_performance.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n--- COUNTRY-WISE SALES PERFORMANCE ---")

print(
    country_performance.head(15).to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Revenue_Contribution": "{:.2f}%".format
        }
    )
)

# Top country
top_country = country_performance.iloc[0]

print("\n--- TOP PERFORMING COUNTRY ---")
print("Country:", top_country["Country"])
print("Revenue:", f"£{top_country['Total_Revenue']:,.2f}")
print(
    "Revenue Contribution:",
    f"{top_country['Revenue_Contribution']:.2f}%"
)

# Country count
print("\nTotal countries:", len(country_performance))
