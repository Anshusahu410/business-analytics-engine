import pandas as pd

sales_df = pd.read_csv(
    "data/real_world/analysis_ready_sales.csv",
    parse_dates=["InvoiceDate"]
)

print("Dataset loaded successfully!")
print("Records:", len(sales_df))
print("Columns:", len(sales_df.columns))

sales_df = pd.read_csv(
    "data/real_world/analysis_ready_sales.csv",
    parse_dates=["InvoiceDate"]
)

print("Dataset loaded successfully!")
print("Records:", len(sales_df))
print("Columns:", len(sales_df.columns))