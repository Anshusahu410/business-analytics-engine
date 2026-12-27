
import pandas as pd

# Load the complete cleaned transaction dataset
clean_df = pd.read_csv(
    "data/real_world/clean_transactions.csv",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string"
    },
    parse_dates=["InvoiceDate"],
    low_memory=False
)

# Select cancellation transactions
cancellations = clean_df[
    clean_df["Transaction_Category"] == "Cancellation"
].copy()

# Calculate cancellation amount
cancellations["Cancellation_Amount"] = (
    cancellations["Quantity"].abs()
    * cancellations["UnitPrice"]
)

print("\n--- CANCELLATION ANALYSIS ---")

print("Total cancellation records:", len(cancellations))

print(
    "Unique cancellation invoices:",
    cancellations["InvoiceNo"].nunique()
)

print(
    "Total cancelled units:",
    f"{cancellations['Quantity'].abs().sum():,}"
)

print(
    "Total cancellation value:",
    f"£{cancellations['Cancellation_Amount'].sum():,.2f}"
)

# Cancellation percentage of positive merchandise sales
total_sales = 10290297.53

cancellation_impact = (
    cancellations["Cancellation_Amount"].sum()
    / total_sales
) * 100

print(
    "Cancellation value as % of merchandise sales:",
    f"{cancellation_impact:.2f}%"
)
