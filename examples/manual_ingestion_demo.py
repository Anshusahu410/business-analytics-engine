
from data_ingestion import load_business_data

# Test CSV
csv_df = load_business_data("data/sales.csv")

print("CSV DATA:")
print(csv_df)

# Test Excel
excel_df = load_business_data("data/sales.xlsx")

print("\nEXCEL DATA:")
print(excel_df)

# Compare total revenue
csv_revenue = (
    csv_df["Quantity"] * csv_df["Unit_Price"]
).sum()

excel_revenue = (
    excel_df["Quantity"] * excel_df["Unit_Price"]
).sum()

print("\nCSV Revenue:", csv_revenue)
print("Excel Revenue:", excel_revenue)
