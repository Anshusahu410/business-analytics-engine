import pandas as pd

# Read Excel file
df = pd.read_excel("data/sales.xlsx")

# Display data
print(df)

# Calculate total revenue
total_revenue = (
    df["Quantity"] * df["Unit_Price"]
).sum()

print("\nTotal Revenue:", total_revenue)