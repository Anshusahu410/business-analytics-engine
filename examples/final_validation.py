
import pandas as pd

# Load datasets
sales_df = pd.read_csv(
    "data/real_world/analysis_ready_sales.csv",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string"
    },
    parse_dates=["InvoiceDate"],
    low_memory=False
)

clean_df = pd.read_csv(
    "data/real_world/clean_transactions.csv",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string"
    },
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# 1. Row count validation
print("\n--- ROW COUNT VALIDATION ---")

print("Clean transactions:", len(clean_df))
print("Analysis-ready sales:", len(sales_df))

# 2. Financial reconciliation
print("\n--- FINANCIAL RECONCILIATION ---")

sales_revenue = sales_df["Line_Amount"].sum()

print("Sales revenue:", f"£{sales_revenue:,.2f}")

# 3. Quantity validation
print("\n--- QUANTITY VALIDATION ---")

print("Total units:", f"{sales_df['Quantity'].sum():,}")
print("Negative quantities:", (sales_df["Quantity"] < 0).sum())
print("Zero quantities:", (sales_df["Quantity"] == 0).sum())

# 4. Price validation
print("\n--- PRICE VALIDATION ---")

print("Negative prices:", (sales_df["UnitPrice"] < 0).sum())
print("Zero prices:", (sales_df["UnitPrice"] == 0).sum())

# 5. Missing values
print("\n--- MISSING VALUE VALIDATION ---")

print("Missing descriptions:", sales_df["Description"].isna().sum())
print("Missing customer IDs:", sales_df["CustomerID"].isna().sum())

# 6. Duplicate validation
print("\n--- DUPLICATE VALIDATION ---")

print("Duplicate records:", sales_df.duplicated().sum())

# 7. Date validation
print("\n--- DATE VALIDATION ---")

print("Start date:", sales_df["InvoiceDate"].min())
print("End date:", sales_df["InvoiceDate"].max())

# 8. Final status
print("\n--- FINAL VALIDATION STATUS ---")

checks = {
    "Sales dataset contains records": len(sales_df) > 0,
    "No negative quantities in sales": (sales_df["Quantity"] < 0).sum() == 0,
    "No zero quantities in sales": (sales_df["Quantity"] == 0).sum() == 0,
    "No negative prices in sales": (sales_df["UnitPrice"] < 0).sum() == 0,
    "No zero prices in sales": (sales_df["UnitPrice"] == 0).sum() == 0,
    "No missing descriptions": sales_df["Description"].isna().sum() == 0,
    "No negative line amounts": (sales_df["Line_Amount"] < 0).sum() == 0,
    "Revenue matches line amount total": abs(
        sales_revenue - sales_df["Line_Amount"].sum()
    ) < 0.01
}

for check, result in checks.items():
    print(f"{check}: {'PASS' if result else 'FAIL'}")

print(
    "\nOverall:",
    "PASS" if all(checks.values()) else "REVIEW REQUIRED"
)
