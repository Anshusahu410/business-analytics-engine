
import pandas as pd

# Read updated CSV
df = pd.read_csv("data/sales.csv")

# Export to Excel
df.to_excel("data/sales.xlsx", index=False)

print("Sales Excel file created successfully!")
print(df)
