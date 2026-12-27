
import pandas as pd

# Load original dataset
file_path = "data/real_world/Online_Retail.xlsx"

df = pd.read_excel(file_path)

# Create a working copy
clean_df = df.copy()

print("\n--- ORIGINAL DATA ---")
print("Rows:", len(df))

print("\n--- WORKING COPY ---")
print("Rows:", len(clean_df))

print("\nOriginal dataset remains unchanged.")


# Step 2: Standardise text columns

text_columns = ["InvoiceNo", "StockCode", "Description", "Country"]

for column in text_columns:
    clean_df[column] = clean_df[column].astype("string").str.strip()

# Standardise descriptions and country names
clean_df["Description"] = clean_df["Description"].str.upper()
clean_df["Country"] = clean_df["Country"].str.strip()

# Validate text columns
print("\n--- TEXT STANDARDISATION CHECK ---")

for column in text_columns:
    print(f"\n{column}")
    print("Missing values:", clean_df[column].isna().sum())
    print("Unique values:", clean_df[column].nunique())

print("\n--- SAMPLE STANDARDISED DATA ---")
print(clean_df[["InvoiceNo", "StockCode", "Description", "Country"]].head())


# Step 3: Missing value analysis

print("\n--- MISSING VALUE ANALYSIS ---")

missing_summary = pd.DataFrame({
    "Missing_Count": clean_df.isnull().sum(),
    "Missing_Percentage": (
        clean_df.isnull().mean() * 100
    ).round(2)
})

print(missing_summary)

# Inspect records with missing descriptions
print("\n--- MISSING DESCRIPTION SAMPLE ---")

print(
    clean_df[clean_df["Description"].isna()]
    .head(10)
    .to_string(index=False)
)

# Inspect records with missing CustomerID
print("\n--- MISSING CUSTOMER ID SAMPLE ---")

print(
    clean_df[clean_df["CustomerID"].isna()]
    .head(10)
    .to_string(index=False)
)


# Step 4: Handle missing values

# Preserve records with missing product descriptions
clean_df["Description"] = (
    clean_df["Description"].fillna("UNKNOWN PRODUCT")
)

# Keep missing CustomerID values unchanged
# They will be excluded only from customer-specific analysis.

print("\n--- MISSING VALUE HANDLING ---")

print("Missing descriptions:", clean_df["Description"].isna().sum())

print("Missing CustomerIDs:", clean_df["CustomerID"].isna().sum())

print("Total rows after handling:", len(clean_df))

print("\n--- UNKNOWN PRODUCT RECORDS ---")

print(
    clean_df[
        clean_df["Description"] == "UNKNOWN PRODUCT"
    ].head(5).to_string(index=False)
)


# Step 5: Duplicate record analysis

# Count exact duplicate rows
duplicate_count = clean_df.duplicated().sum()

print("\n--- DUPLICATE ANALYSIS ---")
print("Exact duplicate rows:", duplicate_count)

# Display duplicate records
duplicates = clean_df[
    clean_df.duplicated(keep=False)
].sort_values(
    by=["InvoiceNo", "StockCode", "InvoiceDate"]
)

print("\n--- DUPLICATE RECORD SAMPLE ---")

print(
    duplicates.head(20).to_string(index=False)
)

# Count duplicate groups
duplicate_groups = (
    clean_df.groupby(
        [
            "InvoiceNo",
            "StockCode",
            "Description",
            "Quantity",
            "InvoiceDate",
            "UnitPrice",
            "CustomerID",
            "Country"
        ],
        dropna=False
    )
    .size()
    .reset_index(name="Occurrences")
)

duplicate_groups = duplicate_groups[
    duplicate_groups["Occurrences"] > 1
]

print("\n--- DUPLICATE GROUP SUMMARY ---")

print("Duplicate groups:", len(duplicate_groups))

print(
    "Records in duplicate groups:",
    duplicate_groups["Occurrences"].sum()
)

print("\n--- MOST FREQUENT DUPLICATE GROUPS ---")

print(
    duplicate_groups.sort_values(
        "Occurrences",
        ascending=False
    ).head(10).to_string(index=False)
)


# Step 6: Financial and quantity validation

print("\n--- QUANTITY VALIDATION ---")

print("Negative quantities:", (clean_df["Quantity"] < 0).sum())

print("Zero quantities:", (clean_df["Quantity"] == 0).sum())

print("Positive quantities:", (clean_df["Quantity"] > 0).sum())


print("\n--- UNIT PRICE VALIDATION ---")

print("Negative prices:", (clean_df["UnitPrice"] < 0).sum())

print("Zero prices:", (clean_df["UnitPrice"] == 0).sum())

print("Positive prices:", (clean_df["UnitPrice"] > 0).sum())


# Identify negative-price records
print("\n--- NEGATIVE PRICE RECORDS ---")

print(
    clean_df[clean_df["UnitPrice"] < 0]
    .to_string(index=False)
)


# Identify zero-price records
print("\n--- ZERO PRICE DESCRIPTION COUNTS ---")

print(
    clean_df[clean_df["UnitPrice"] == 0]["Description"]
    .value_counts(dropna=False)
    .head(15)
)


# Identify non-standard stock codes
print("\n--- NON-STANDARD STOCK CODES ---")

print(
    clean_df[
        clean_df["StockCode"].astype(str).str.contains(
            r"[^0-9A-Za-z]",
            regex=True
        )
    ]["StockCode"]
    .value_counts()
    .head(20)
)



# Step 7: Improved transaction classification

import numpy as np

invoice_is_cancelled = (
    clean_df["InvoiceNo"]
    .astype("string")
    .str.startswith("C", na=False)
)

negative_price = clean_df["UnitPrice"] < 0

negative_quantity_regular = (
    (~invoice_is_cancelled) &
    (clean_df["Quantity"] < 0)
)

zero_price = clean_df["UnitPrice"] == 0

special_codes = [
    "BANK CHARGES",
    "POST",
    "DOT",
    "M",
    "AMAZONFEE"
]

special_stock_code = clean_df["StockCode"].isin(special_codes)

conditions = [
    negative_price,
    invoice_is_cancelled,
    negative_quantity_regular,
    zero_price,
    special_stock_code
]

categories = [
    "Financial Adjustment",
    "Cancellation",
    "Other Negative Quantity",
    "Zero Price",
    "Special / Non-Merchandise"
]

clean_df["Transaction_Category"] = np.select(
    conditions,
    categories,
    default="Regular Merchandise"
)

print("\n--- IMPROVED TRANSACTION CATEGORY SUMMARY ---")

print(
    clean_df["Transaction_Category"]
    .value_counts()
)

print(
    "\nTotal classified records:",
    clean_df["Transaction_Category"].value_counts().sum()
)

print("\n--- VALIDATION ---")

print(
    "Original rows:",
    len(df)
)

print(
    "Classified rows:",
    len(clean_df)
)

print(
    "Cancellation rows:",
    (clean_df["Transaction_Category"] == "Cancellation").sum()
)

print(
    "Zero-price category:",
    (clean_df["Transaction_Category"] == "Zero Price").sum()
)


# Step 8: Review transaction categories

for category in clean_df["Transaction_Category"].unique():

    print(f"\n--- {category} ---")

    category_df = clean_df[
        clean_df["Transaction_Category"] == category
    ]

    print("Records:", len(category_df))

    print(
        category_df[
            [
                "InvoiceNo",
                "StockCode",
                "Description",
                "Quantity",
                "UnitPrice"
            ]
        ].head(5)
    )

# Step 9: Additional transaction flags

clean_df["Is_Zero_Price"] = clean_df["UnitPrice"] == 0

clean_df["Is_Negative_Quantity"] = clean_df["Quantity"] < 0

clean_df["Is_Cancellation_Invoice"] = (
    clean_df["InvoiceNo"].astype("string").str.startswith("C", na=False)
)

clean_df["Is_Negative_Price"] = clean_df["UnitPrice"] < 0

print("\n--- TRANSACTION FLAG SUMMARY ---")

flag_columns = [
    "Is_Zero_Price",
    "Is_Negative_Quantity",
    "Is_Cancellation_Invoice",
    "Is_Negative_Price"
]

for column in flag_columns:
    print(f"{column}: {clean_df[column].sum():,}")

# Step 10: Investigate negative quantities
# that are not cancellation invoices

negative_regular_df = clean_df[
    (clean_df["Is_Negative_Quantity"]) &
    (~clean_df["Is_Cancellation_Invoice"])
].copy()

print("\n--- NEGATIVE QUANTITY INVESTIGATION ---")

print("Total records:", len(negative_regular_df))

print(
    "\nTop descriptions:"
)

print(
    negative_regular_df["Description"]
    .value_counts()
    .head(15)
)

print("\nTop stock codes:")

print(
    negative_regular_df["StockCode"]
    .value_counts()
    .head(15)
)

print("\nUnit price summary:")

print(
    negative_regular_df["UnitPrice"].describe()
)

print("\nSample records:")

print(
    negative_regular_df[
        [
            "InvoiceNo",
            "StockCode",
            "Description",
            "Quantity",
            "UnitPrice",
            "Country"
        ]
    ].head(15)
)

# Step 11: Financial validation

clean_df["Line_Amount"] = (
    clean_df["Quantity"] * clean_df["UnitPrice"]
)

print("\n--- FINANCIAL VALIDATION ---")

print(
    "Total positive line amounts:",
    clean_df.loc[
        clean_df["Line_Amount"] > 0,
        "Line_Amount"
    ].sum()
)

print(
    "Total negative line amounts:",
    clean_df.loc[
        clean_df["Line_Amount"] < 0,
        "Line_Amount"
    ].sum()
)

print(
    "Total zero line amounts:",
    (clean_df["Line_Amount"] == 0).sum()
)

print(
    "\nNegative line amount records:"
)

print(
    clean_df.loc[
        clean_df["Line_Amount"] < 0,
        [
            "InvoiceNo",
            "StockCode",
            "Description",
            "Quantity",
            "UnitPrice",
            "Line_Amount",
            "Transaction_Category"
        ]
    ].head(15)
)


# Step 12: Financial summary by transaction category

category_summary = (
    clean_df
    .groupby("Transaction_Category")
    .agg(
        Total_Records=("InvoiceNo", "count"),
        Total_Quantity=("Quantity", "sum"),
        Total_Line_Amount=("Line_Amount", "sum")
    )
    .sort_values(
        by="Total_Line_Amount",
        ascending=False
    )
)

print("\n--- CATEGORY-WISE FINANCIAL SUMMARY ---")

print(category_summary.round(2))

# Step 13: Create analysis-ready merchandise sales dataset

sales_df = clean_df[
    (clean_df["Transaction_Category"] == "Regular Merchandise") &
    (clean_df["Quantity"] > 0) &
    (clean_df["UnitPrice"] > 0)
].copy()

print("\n--- ANALYSIS-READY SALES DATASET ---")

print("Original dataset rows:", len(clean_df))
print("Sales dataset rows:", len(sales_df))

print(
    "Total units sold:",
    sales_df["Quantity"].sum()
)

print(
    "Total merchandise sales:",
    round(sales_df["Line_Amount"].sum(), 2)
)

print(
    "Unique invoices:",
    sales_df["InvoiceNo"].nunique()
)

print(
    "Unique customers:",
    sales_df["CustomerID"].nunique()
)

print("\nDataset preview:")

print(sales_df.head())

# Save analysis-ready dataset for reuse

# Save cleaned datasets for faster analysis

clean_df.to_csv(
    "data/real_world/clean_transactions.csv",
    index=False
)

sales_df.to_csv(
    "data/real_world/analysis_ready_sales.csv",
    index=False
)

print("\nCached datasets saved successfully!")

print("Analysis-ready dataset saved!")

# Save cleaned datasets for faster analysis
clean_df.to_csv(
    "data/real_world/clean_transactions.csv",
    index=False
)

sales_df.to_csv(
    "data/real_world/analysis_ready_sales.csv",
    index=False
)

print("\nCached datasets saved successfully!")


# Step 14: Validate analysis-ready sales dataset

print("\n--- SALES DATA QUALITY CHECK ---")

print("Missing descriptions:", sales_df["Description"].isna().sum())

print("Missing customer IDs:", sales_df["CustomerID"].isna().sum())

print("Zero or negative quantities:", (sales_df["Quantity"] <= 0).sum())

print("Zero or negative prices:", (sales_df["UnitPrice"] <= 0).sum())

print("Duplicate rows:", sales_df.duplicated().sum())

print(
    "Negative line amounts:",
    (sales_df["Line_Amount"] < 0).sum()
)

print(
    "\nDate range:",
    sales_df["InvoiceDate"].min(),
    "to",
    sales_df["InvoiceDate"].max()
)

print("\nDataset shape:", sales_df.shape)

# Step 15: Monthly business performance

sales_df["Sales_Month"] = (
    sales_df["InvoiceDate"].dt.to_period("M")
)

monthly_sales = (
    sales_df
    .groupby("Sales_Month")
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
)

monthly_sales["Average_Order_Value"] = (
    monthly_sales["Total_Revenue"] /
    monthly_sales["Total_Orders"]
)

print("\n--- MONTHLY BUSINESS PERFORMANCE ---")

print(
    monthly_sales.to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Average_Order_Value": "{:,.2f}".format
        }
    )
)

# Step 16: Month-over-month revenue growth

monthly_sales["Previous_Month_Revenue"] = (
    monthly_sales["Total_Revenue"].shift(1)
)

monthly_sales["Revenue_Growth_Percentage"] = (
    (
        monthly_sales["Total_Revenue"] -
        monthly_sales["Previous_Month_Revenue"]
    )
    / monthly_sales["Previous_Month_Revenue"]
) * 100

print("\n--- MONTH-OVER-MONTH REVENUE GROWTH ---")

print(
    monthly_sales[
        [
            "Sales_Month",
            "Total_Revenue",
            "Previous_Month_Revenue",
            "Revenue_Growth_Percentage"
        ]
    ].to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Previous_Month_Revenue": (
                lambda x: "-" if pd.isna(x) else f"{x:,.2f}"
            ),
            "Revenue_Growth_Percentage": (
                lambda x: "-" if pd.isna(x) else f"{x:.2f}%"
            )
        }
    )
)

# Step 17: Product performance analysis

product_performance = (
    sales_df
    .groupby(["StockCode", "Description"])
    .agg(
        Total_Units=("Quantity", "sum"),
        Total_Revenue=("Line_Amount", "sum"),
        Total_Invoices=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values(
        by="Total_Revenue",
        ascending=False
    )
)

print("\n--- TOP 10 PRODUCTS BY REVENUE ---")

print(
    product_performance.head(10).to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format
        }
    )
)

print("\n--- TOP 10 PRODUCTS BY QUANTITY ---")

print(
    product_performance.sort_values(
        by="Total_Units",
        ascending=False
    ).head(10).to_string(index=False)
)

# Step 18: Investigate product sales concentration

product_performance["Revenue_Per_Invoice"] = (
    product_performance["Total_Revenue"] /
    product_performance["Total_Invoices"]
)

product_performance["Units_Per_Invoice"] = (
    product_performance["Total_Units"] /
    product_performance["Total_Invoices"]
)

print("\n--- PRODUCTS WITH HIGHEST UNITS PER INVOICE ---")

print(
    product_performance.sort_values(
        by="Units_Per_Invoice",
        ascending=False
    ).head(15)[
        [
            "StockCode",
            "Description",
            "Total_Units",
            "Total_Invoices",
            "Units_Per_Invoice",
            "Total_Revenue"
        ]
    ].to_string(
        index=False,
        formatters={
            "Units_Per_Invoice": "{:,.2f}".format,
            "Total_Revenue": "{:,.2f}".format
        }
    )
)

# Step 19: Product anomaly flags

product_performance["High_Units_Per_Invoice"] = (
    product_performance["Units_Per_Invoice"] > 100
)

product_performance["Low_Invoice_Frequency"] = (
    product_performance["Total_Invoices"] <= 2
)

product_performance["High_Revenue"] = (
    product_performance["Total_Revenue"] > 50000
)

# Combined investigation flag

product_performance["Needs_Investigation"] = (
    product_performance["High_Units_Per_Invoice"] &
    product_performance["Low_Invoice_Frequency"]
)

print("\n--- PRODUCT ANOMALY SUMMARY ---")

print(
    product_performance[
        product_performance["Needs_Investigation"]
    ][
        [
            "StockCode",
            "Description",
            "Total_Units",
            "Total_Invoices",
            "Units_Per_Invoice",
            "Total_Revenue",
            "Needs_Investigation"
        ]
    ].sort_values(
        by="Total_Revenue",
        ascending=False
    ).to_string(index=False)
)

print(
    "\nTotal products requiring investigation:",
    product_performance["Needs_Investigation"].sum()
)

# Step 20: Product revenue contribution

total_merchandise_revenue = (
    product_performance["Total_Revenue"].sum()
)

product_performance["Revenue_Contribution_Percentage"] = (
    product_performance["Total_Revenue"] /
    total_merchandise_revenue
) * 100

product_performance["Revenue_Rank"] = (
    product_performance["Total_Revenue"]
    .rank(method="dense", ascending=False)
    .astype(int)
)

# Sort by revenue contribution
product_performance = product_performance.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n--- TOP 15 PRODUCTS BY REVENUE CONTRIBUTION ---")

print(
    product_performance[
        [
            "Revenue_Rank",
            "StockCode",
            "Description",
            "Total_Revenue",
            "Revenue_Contribution_Percentage",
            "Needs_Investigation"
        ]
    ].head(15).to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Revenue_Contribution_Percentage": "{:.2f}%".format
        }
    )
)

print(
    "\nTotal merchandise revenue:",
    f"£{total_merchandise_revenue:,.2f}"
)
# Step 21: Pareto analysis

product_performance["Cumulative_Revenue"] = (
    product_performance["Total_Revenue"].cumsum()
)

product_performance["Cumulative_Revenue_Percentage"] = (
    product_performance["Cumulative_Revenue"] /
    total_merchandise_revenue
) * 100

# Find how many products generate approximately 80% revenue

products_for_80_percent = (
    product_performance[
        product_performance["Cumulative_Revenue_Percentage"] <= 80
    ]
)

print("\n--- PARETO ANALYSIS ---")

print("Total unique products:", len(product_performance))

print(
    "Products contributing up to 80% revenue:",
    len(products_for_80_percent)
)

print(
    "Revenue contribution:",
    f"{products_for_80_percent['Total_Revenue'].sum() / total_merchandise_revenue * 100:.2f}%"
)

print("\n--- TOP 20 PRODUCTS: CUMULATIVE CONTRIBUTION ---")

print(
    product_performance[
        [
            "Revenue_Rank",
            "StockCode",
            "Description",
            "Total_Revenue",
            "Revenue_Contribution_Percentage",
            "Cumulative_Revenue_Percentage"
        ]
    ].head(20).to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Revenue_Contribution_Percentage": "{:.2f}%".format,
            "Cumulative_Revenue_Percentage": "{:.2f}%".format
        }
    )
)

# Step 22: ABC product classification

product_performance["ABC_Category"] = "C"

product_performance.loc[
    product_performance["Cumulative_Revenue_Percentage"] <= 80,
    "ABC_Category"
] = "A"

product_performance.loc[
    (
        product_performance["Cumulative_Revenue_Percentage"] > 80
    ) &
    (
        product_performance["Cumulative_Revenue_Percentage"] <= 95
    ),
    "ABC_Category"
] = "B"

print("\n--- ABC PRODUCT CLASSIFICATION ---")

abc_summary = (
    product_performance
    .groupby("ABC_Category")
    .agg(
        Total_Products=("StockCode", "count"),
        Total_Revenue=("Total_Revenue", "sum")
    )
)

abc_summary["Revenue_Percentage"] = (
    abc_summary["Total_Revenue"] /
    total_merchandise_revenue
) * 100

abc_summary["Product_Percentage"] = (
    abc_summary["Total_Products"] /
    len(product_performance)
) * 100

print(abc_summary.round(2))

print("\n--- ABC CATEGORY COUNTS ---")
print(product_performance["ABC_Category"].value_counts())

# Step 23: Customer performance analysis

customer_df = sales_df.dropna(
    subset=["CustomerID"]
).copy()

customer_performance = (
    customer_df
    .groupby("CustomerID")
    .agg(
        Total_Revenue=("Line_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Total_Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
)

customer_performance["Average_Order_Value"] = (
    customer_performance["Total_Revenue"] /
    customer_performance["Total_Orders"]
)

customer_performance = customer_performance.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n--- TOP 15 CUSTOMERS BY REVENUE ---")

print(
    customer_performance.head(15).to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Average_Order_Value": "{:,.2f}".format
        }
    )
)

print("\n--- CUSTOMER SUMMARY ---")

print("Total identified customers:", customer_performance["CustomerID"].nunique())

print(
    "Total customer revenue:",
    f"£{customer_performance['Total_Revenue'].sum():,.2f}"
)

print(
    "Average customer revenue:",
    f"£{customer_performance['Total_Revenue'].mean():,.2f}"
)
# Step 24: Customer revenue concentration

customer_performance = customer_performance.sort_values(
    by="Total_Revenue",
    ascending=False
).reset_index(drop=True)

customer_performance["Customer_Rank"] = (
    customer_performance.index + 1
)

customer_performance["Cumulative_Revenue"] = (
    customer_performance["Total_Revenue"].cumsum()
)

customer_performance["Cumulative_Revenue_Percentage"] = (
    customer_performance["Cumulative_Revenue"] /
    customer_performance["Total_Revenue"].sum()
) * 100

customer_performance["Customer_Percentage"] = (
    customer_performance["Customer_Rank"] /
    len(customer_performance)
) * 100

# Top 10% of customers
top_10_percent_count = int(
    len(customer_performance) * 0.10
)

top_10_percent_customers = customer_performance.head(
    top_10_percent_count
)

top_10_revenue = top_10_percent_customers[
    "Total_Revenue"
].sum()

top_10_revenue_percentage = (
    top_10_revenue /
    customer_performance["Total_Revenue"].sum()
) * 100

print("\n--- CUSTOMER REVENUE CONCENTRATION ---")

print("Total identified customers:", len(customer_performance))

print("Top 10% customer count:", top_10_percent_count)

print("Top 10% customer revenue:", f"£{top_10_revenue:,.2f}")

print(
    "Top 10% revenue contribution:",
    f"{top_10_revenue_percentage:.2f}%"
)

print("\n--- TOP 10 CUSTOMERS ---")

print(
    customer_performance.head(10)[
        [
            "Customer_Rank",
            "CustomerID",
            "Total_Revenue",
            "Total_Orders",
            "Cumulative_Revenue_Percentage"
        ]
    ].to_string(
        index=False,
        formatters={
            "Total_Revenue": "{:,.2f}".format,
            "Cumulative_Revenue_Percentage": "{:.2f}%".format
        }
    )
)

print("\n--- TOP 10% CUSTOMER SUMMARY ---")

print("Top 10% customer count:", top_10_percent_count)

print("Top 10% customer revenue:", f"£{top_10_revenue:,.2f}")

print(
    "Top 10% revenue contribution:",
    f"{top_10_revenue_percentage:.2f}%"
)

# Step 25: Customer segmentation

customer_performance["Customer_Segment"] = "Low Value"

customer_performance.loc[
    customer_performance["Customer_Rank"] <= top_10_percent_count,
    "Customer_Segment"
] = "High Value"

customer_performance.loc[
    (
        customer_performance["Customer_Rank"] > top_10_percent_count
    ) &
    (
        customer_performance["Customer_Rank"] <= int(
            len(customer_performance) * 0.50
        )
    ),
    "Customer_Segment"
] = "Medium Value"


# Segment-wise summary

customer_segment_summary = (
    customer_performance
    .groupby("Customer_Segment")
    .agg(
        Total_Customers=("CustomerID", "count"),
        Total_Revenue=("Total_Revenue", "sum"),
        Average_Revenue=("Total_Revenue", "mean"),
        Total_Orders=("Total_Orders", "sum")
    )
)

customer_segment_summary["Revenue_Contribution"] = (
    customer_segment_summary["Total_Revenue"] /
    customer_performance["Total_Revenue"].sum()
) * 100

print("\n--- CUSTOMER SEGMENTATION SUMMARY ---")

print(customer_segment_summary.round(2))

# Step 26: Customer purchasing frequency

customer_performance["Purchase_Frequency"] = "Frequent"

customer_performance.loc[
    customer_performance["Total_Orders"] == 1,
    "Purchase_Frequency"
] = "One-time"

customer_performance.loc[
    customer_performance["Total_Orders"].between(2, 5),
    "Purchase_Frequency"
] = "Occasional"

customer_performance.loc[
    customer_performance["Total_Orders"].between(6, 20),
    "Purchase_Frequency"
] = "Regular"


# Frequency summary

frequency_summary = (
    customer_performance
    .groupby("Purchase_Frequency")
    .agg(
        Total_Customers=("CustomerID", "count"),
        Total_Revenue=("Total_Revenue", "sum"),
        Average_Revenue=("Total_Revenue", "mean"),
        Total_Orders=("Total_Orders", "sum")
    )
)

frequency_summary["Customer_Percentage"] = (
    frequency_summary["Total_Customers"] /
    len(customer_performance)
) * 100

frequency_summary["Revenue_Percentage"] = (
    frequency_summary["Total_Revenue"] /
    customer_performance["Total_Revenue"].sum()
) * 100

print("\n--- CUSTOMER PURCHASING FREQUENCY ---")

print(frequency_summary.round(2))

# Step 27: Customer retention and repeat purchase analysis

total_customers = len(customer_performance)

repeat_customers = customer_performance[
    customer_performance["Total_Orders"] > 1
]

one_time_customers = customer_performance[
    customer_performance["Total_Orders"] == 1
]

repeat_customer_count = len(repeat_customers)

repeat_customer_percentage = (
    repeat_customer_count / total_customers
) * 100

one_time_customer_percentage = (
    len(one_time_customers) / total_customers
) * 100

repeat_customer_revenue = (
    repeat_customers["Total_Revenue"].sum()
)

print("\n--- CUSTOMER RETENTION ANALYSIS ---")

print("Total identified customers:", total_customers)

print(
    "Repeat customers:",
    repeat_customer_count
)

print(
    "Repeat customer percentage:",
    f"{repeat_customer_percentage:.2f}%"
)

print(
    "One-time customers:",
    len(one_time_customers)
)

print(
    "One-time customer percentage:",
    f"{one_time_customer_percentage:.2f}%"
)

print(
    "Repeat customer revenue:",
    f"£{repeat_customer_revenue:,.2f}"
)

print(
    "Repeat customer revenue contribution:",
    f"{repeat_customer_revenue / customer_performance['Total_Revenue'].sum() * 100:.2f}%"
)