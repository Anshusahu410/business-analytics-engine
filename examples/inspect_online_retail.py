
import pandas as pd

file_path = "data/real_world/Online_Retail.xlsx"

df = pd.read_excel(file_path)

# 1. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 2. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 3. Data types and non-null values
print("\n--- DATASET INFORMATION ---")
df.info()

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 5. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(f"Total duplicates: {df.duplicated().sum()}")

# 6. Basic statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))


# 7. Investigating unusual transactions

print("\n--- DATE RANGE ---")
print("First transaction:", df["InvoiceDate"].min())
print("Last transaction:", df["InvoiceDate"].max())

print("\n--- CANCELLATION INVOICES ---")
cancelled = df["InvoiceNo"].astype(str).str.startswith("C")
print("Cancellation records:", cancelled.sum())

print("\n--- NEGATIVE QUANTITIES ---")
print("Negative quantity records:", (df["Quantity"] < 0).sum())

print("\n--- ZERO OR NEGATIVE PRICES ---")
print("Zero price records:", (df["UnitPrice"] == 0).sum())
print("Negative price records:", (df["UnitPrice"] < 0).sum())

print("\n--- QUANTITY SUMMARY ---")
print(df["Quantity"].describe())

print("\n--- MISSING VALUE PERCENTAGE ---")
print((df.isnull().mean() * 100).round(2))


# 8. Investigating unusual records

# Negative quantities that are NOT cancellation invoices
negative_not_cancelled = df[
    (df["Quantity"] < 0) &
    (~df["InvoiceNo"].astype(str).str.startswith("C"))
]

print("\n--- NEGATIVE QUANTITY WITHOUT CANCELLATION PREFIX ---")
print("Total records:", len(negative_not_cancelled))
print(negative_not_cancelled.head(10).to_string(index=False))


# Cancellation invoices with positive quantities
cancelled_positive = df[
    (df["InvoiceNo"].astype(str).str.startswith("C")) &
    (df["Quantity"] > 0)
]

print("\n--- CANCELLATION INVOICES WITH POSITIVE QUANTITY ---")
print("Total records:", len(cancelled_positive))
print(cancelled_positive.head(10).to_string(index=False))


# Records with zero prices
zero_price = df[df["UnitPrice"] == 0]

print("\n--- ZERO PRICE RECORDS ---")
print(zero_price.head(10).to_string(index=False))


# Records with negative prices
negative_price = df[df["UnitPrice"] < 0]

print("\n--- NEGATIVE PRICE RECORDS ---")
print(negative_price.to_string(index=False))


# Records with unusually large quantities
large_quantity = df[df["Quantity"].abs() > 10000]

print("\n--- LARGE QUANTITY RECORDS ---")
print(large_quantity.to_string(index=False))


# 9. Transaction classification

is_cancelled = df["InvoiceNo"].astype(str).str.startswith("C")

print("\n--- TRANSACTION CLASSIFICATION ---")

print("Total records:", len(df))

print("Cancellation rows:", is_cancelled.sum())

print("Positive quantity rows:", (df["Quantity"] > 0).sum())

print("Negative quantity rows:", (df["Quantity"] < 0).sum())

print("Zero quantity rows:", (df["Quantity"] == 0).sum())

print("\n--- QUANTITY AND INVOICE TYPE COMPARISON ---")

print(
    df.assign(
        Invoice_Type=is_cancelled.map({
            True: "Cancellation",
            False: "Regular"
        }),
        Quantity_Type=df["Quantity"].map(
            lambda x: "Negative" if x < 0
            else "Positive" if x > 0
            else "Zero"
        )
    )
    .groupby(["Invoice_Type", "Quantity_Type"])
    .size()
    .unstack(fill_value=0)
)

print("\n--- ZERO PRICE DESCRIPTION SUMMARY ---")

print(
    df[df["UnitPrice"] == 0]["Description"]
    .value_counts(dropna=False)
    .head(15)
)

print("\n--- DUPLICATE RECORD SAMPLE ---")

print(
    df[df.duplicated(keep=False)]
    .head(10)
    .to_string(index=False)
)