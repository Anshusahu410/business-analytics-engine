import pandas as pd

df = pd.read_csv("data/sales.csv")

print(df)

print("\nTotal Revenue:")
print((df["Quantity"] * df["Unit_Price"]).sum())