
import pandas as pd

file_path = "data/real_world/Online_Retail.xlsx"

df = pd.read_excel(file_path)

# Classify invoice type
df["Invoice_Type"] = "Regular"

df.loc[
    df["InvoiceNo"].astype(str).str.startswith("C"),
    "Invoice_Type"
] = "Cancellation"

# Classify quantity type
df["Quantity_Type"] = "Positive"

df.loc[df["Quantity"] < 0, "Quantity_Type"] = "Negative"

df.loc[df["Quantity"] == 0, "Quantity_Type"] = "Zero"

# Classify price type
df["Price_Type"] = "Positive"

df.loc[df["UnitPrice"] == 0, "Price_Type"] = "Zero"

df.loc[df["UnitPrice"] < 0, "Price_Type"] = "Negative"

# Calculate line amount
df["Line_Amount"] = df["Quantity"] * df["UnitPrice"]

# Display classification summary
print("\n--- INVOICE TYPE SUMMARY ---")
print(df["Invoice_Type"].value_counts())

print("\n--- QUANTITY TYPE SUMMARY ---")
print(df["Quantity_Type"].value_counts())

print("\n--- PRICE TYPE SUMMARY ---")
print(df["Price_Type"].value_counts())

print("\n--- SAMPLE CLASSIFIED DATA ---")
print(
    df[
        [
            "InvoiceNo",
            "StockCode",
            "Quantity",
            "UnitPrice",
            "Invoice_Type",
            "Quantity_Type",
            "Price_Type",
            "Line_Amount"
        ]
    ].head(10)
)


# 5. Business sales analysis

# Select regular invoices with positive quantities
sales_df = df[
    (df["Invoice_Type"] == "Regular") &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate sales metrics
total_units = sales_df["Quantity"].sum()

total_revenue = sales_df["Line_Amount"].sum()

total_invoices = sales_df["InvoiceNo"].nunique()

total_customers = sales_df["CustomerID"].nunique()

average_order_value = (
    total_revenue / total_invoices
    if total_invoices > 0 else 0
)

# Display results
print("\n--- BUSINESS SALES SUMMARY ---")

print(f"Total units sold: {total_units:,}")

print(f"Total revenue: £{total_revenue:,.2f}")

print(f"Total invoices: {total_invoices:,}")

print(f"Unique identified customers: {total_customers:,}")

print(f"Average order value: £{average_order_value:,.2f}")


# 6. Monthly sales performance analysis

# Extract month and year from InvoiceDate
sales_df["Sales_Month"] = (
    sales_df["InvoiceDate"].dt.to_period("M")
)

# Group sales by month
monthly_sales = (
    sales_df.groupby("Sales_Month")
    .agg(
        Total_Units=("Quantity", "sum"),
        Total_Revenue=("Line_Amount", "sum"),
        Total_Invoices=("InvoiceNo", "nunique")
    )
    .reset_index()
)

# Calculate monthly average order value
monthly_sales["Average_Order_Value"] = (
    monthly_sales["Total_Revenue"] /
    monthly_sales["Total_Invoices"]
)

# Display monthly performance
print("\n--- MONTHLY SALES PERFORMANCE ---")
print(monthly_sales.to_string(index=False))



# Calculate month-over-month revenue growth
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

# Round for readability
monthly_sales["Revenue_Growth_Percentage"] = (
    monthly_sales["Revenue_Growth_Percentage"].round(2)
)

print("\n--- MONTH-OVER-MONTH REVENUE GROWTH ---")

print(
    monthly_sales[
        [
            "Sales_Month",
            "Total_Revenue",
            "Previous_Month_Revenue",
            "Revenue_Growth_Percentage"
        ]
    ].to_string(index=False)
)

# Identify best-performing month
best_month = monthly_sales.loc[
    monthly_sales["Total_Revenue"].idxmax()
]

print("\n--- BEST REVENUE MONTH ---")
print("Month:", best_month["Sales_Month"])
print(f"Revenue: £{best_month['Total_Revenue']:,.2f}")
print(f"Units sold: {best_month['Total_Units']:,}")


# 7. Product performance analysis

product_sales = (
    sales_df.groupby(["StockCode", "Description"])
    .agg(
        Total_Units=("Quantity", "sum"),
        Total_Revenue=("Line_Amount", "sum"),
        Total_Invoices=("InvoiceNo", "nunique")
    )
    .reset_index()
)

# Sort products by revenue
top_products = product_sales.sort_values(
    by="Total_Revenue",
    ascending=False
).head(10)

print("\n--- TOP 10 PRODUCTS BY REVENUE ---")

print(
    top_products.to_string(
        index=False,
        formatters={
            "Total_Revenue": "£{:,.2f}".format
        }
    )
)

# Top products by quantity
top_quantity_products = product_sales.sort_values(
    by="Total_Units",
    ascending=False
).head(10)

print("\n--- TOP 10 PRODUCTS BY UNITS SOLD ---")

print(
    top_quantity_products.to_string(
        index=False,
        formatters={
            "Total_Revenue": "£{:,.2f}".format
        }
    )
)


# 8. Cancellation impact analysis

cancelled_df = df[
    df["Invoice_Type"] == "Cancellation"
].copy()

cancelled_df["Cancellation_Amount"] = (
    cancelled_df["Quantity"] * cancelled_df["UnitPrice"]
)

print("\n--- CANCELLATION IMPACT ---")

print("Cancellation records:", len(cancelled_df))

print(
    "Unique cancellation invoices:",
    cancelled_df["InvoiceNo"].nunique()
)

print(
    "Total cancelled units:",
    abs(cancelled_df["Quantity"].sum())
)

print(
    "Cancellation amount:",
    f"£{abs(cancelled_df['Cancellation_Amount'].sum()):,.2f}"
)

print("\n--- LARGEST CANCELLED TRANSACTIONS ---")

print(
    cancelled_df.assign(
        Absolute_Amount=cancelled_df["Cancellation_Amount"].abs()
    )
    .sort_values("Absolute_Amount", ascending=False)
    [[
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "UnitPrice",
        "Cancellation_Amount"
    ]]
    .head(10)
    .to_string(index=False)
)


# 9. Preliminary net sales analysis

# Positive regular sales
positive_sales = df[
    (df["Invoice_Type"] == "Regular") &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

positive_revenue = positive_sales["Line_Amount"].sum()

# Cancellation transaction values
cancellation_revenue = cancelled_df[
    "Cancellation_Amount"
].sum()

# Net transaction value
preliminary_net_revenue = (
    positive_revenue + cancellation_revenue
)

print("\n--- PRELIMINARY NET SALES ANALYSIS ---")

print(f"Positive sales: £{positive_revenue:,.2f}")

print(
    f"Cancellation value: "
    f"£{cancellation_revenue:,.2f}"
)

print(
    f"Preliminary net transaction value: "
    f"£{preliminary_net_revenue:,.2f}"
)

print(
    f"Cancellation impact: "
    f"{abs(cancellation_revenue) / positive_revenue * 100:.2f}%"
)
