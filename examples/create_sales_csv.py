
import pandas as pd
from pathlib import Path

# Create data folder if it doesn't exist
Path("data").mkdir(exist_ok=True)

# Prepare sales data
sales_data = {
    "Product": [
        "Laptop",
        "Mobile",
        "Chair",
        "Table",
        "Monitor"
    ],
    "Category": [
        "Electronics",
        "Electronics",
        "Furniture",
        "Furniture",
        "Electronics"
    ],
    "Quantity": [5, 10, 8, 4, 6],
    "Unit_Price": [50000, 20000, 3000, 7000, 12000],
    "Unit_Cost": [42000, 15000, 2000, 5000, 9000]
}

# Create DataFrame
df = pd.DataFrame(sales_data)

# Save CSV
df.to_csv("data/sales.csv", index=False)

print("Sales CSV created successfully!")
print(df)
