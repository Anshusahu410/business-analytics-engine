
import pandas as pd


def calculate_monthly_performance(sales_df):
    """
    Calculate monthly retail KPIs.

    Customer counts include identified customers only.
    Revenue is gross merchandise sales before cancellations.
    """

    required_columns = [
        "InvoiceNo",
        "StockCode",
        "Quantity",
        "InvoiceDate",
        "CustomerID",
        "Line_Amount"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in sales_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if sales_df.empty:
        raise ValueError("Sales dataset is empty.")

    df = sales_df.copy()

    if not pd.api.types.is_datetime64_any_dtype(
        df["InvoiceDate"]
    ):
        raise ValueError(
            "InvoiceDate must be a datetime column."
        )

    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month

    monthly_kpis = (
        df.groupby(["Year", "Month"])
        .agg(
            Total_Revenue=("Line_Amount", "sum"),
            Total_Units=("Quantity", "sum"),
            Total_Orders=("InvoiceNo", "nunique"),
            Total_Customers=("CustomerID", "nunique"),
            Total_Products=("StockCode", "nunique")
        )
        .reset_index()
        .sort_values(["Year", "Month"])
        .reset_index(drop=True)
    )

    monthly_kpis["Average_Order_Value"] = (
        monthly_kpis["Total_Revenue"]
        .div(monthly_kpis["Total_Orders"].replace(0, float("nan")))
    )

    monthly_kpis["Revenue_Per_Unit"] = (
        monthly_kpis["Total_Revenue"]
        .div(monthly_kpis["Total_Units"].replace(0, float("nan")))
    )

    monthly_kpis["Revenue_Growth_Percentage"] = (
        monthly_kpis["Total_Revenue"]
        .pct_change(fill_method=None)
        .mul(100)
    )

    return monthly_kpis.round(2)


def calculate_product_performance(sales_df):
    """
    Calculate product-level sales performance.

    Products are identified by StockCode and Description.
    Revenue contribution is based on total merchandise revenue.
    """

    required_columns = [
        "StockCode",
        "Description",
        "InvoiceNo",
        "Quantity",
        "Line_Amount"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in sales_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if sales_df.empty:
        raise ValueError("Sales dataset is empty.")

    df = sales_df.copy()

    product_performance = (
        df.groupby(["StockCode", "Description"])
        .agg(
            Total_Revenue=("Line_Amount", "sum"),
            Total_Units=("Quantity", "sum"),
            Total_Orders=("InvoiceNo", "nunique")
        )
        .reset_index()
    )

    product_performance["Average_Selling_Price"] = (
        product_performance["Total_Revenue"]
        .div(
            product_performance["Total_Units"].replace(
                0, float("nan")
            )
        )
    )

    total_revenue = product_performance["Total_Revenue"].sum()

    if total_revenue == 0:
        product_performance["Revenue_Contribution_Percentage"] = 0.0
    else:
        product_performance["Revenue_Contribution_Percentage"] = (
            product_performance["Total_Revenue"]
            .div(total_revenue)
            .mul(100)
        )

    product_performance = product_performance.sort_values(
        "Total_Revenue",
        ascending=False
    ).reset_index(drop=True)

    product_performance["Revenue_Rank"] = (
        product_performance["Total_Revenue"]
        .rank(method="dense", ascending=False)
        .astype(int)
    )

    numeric_columns = [
        "Total_Revenue",
        "Average_Selling_Price"
    ]

    product_performance[numeric_columns] = (
        product_performance[numeric_columns].round(2)
    )

    return product_performance

def calculate_customer_performance(sales_df):
    """
    Calculate customer-level retail performance.

    Customers with missing CustomerID are excluded
    because they cannot be individually identified.
    """

    required_columns = [
        "CustomerID",
        "InvoiceNo",
        "InvoiceDate",
        "Quantity",
        "Line_Amount"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in sales_df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if sales_df.empty:
        raise ValueError("Sales dataset is empty.")

    df = sales_df.copy()

    if not pd.api.types.is_datetime64_any_dtype(
        df["InvoiceDate"]
    ):
        raise ValueError(
            "InvoiceDate must be a datetime column."
        )

    # Keep only customers with an identifiable CustomerID.
    df = df.dropna(subset=["CustomerID"])

    if df.empty:
        raise ValueError(
            "No identified customers available for analysis."
        )

    customer_performance = (
        df.groupby("CustomerID")
        .agg(
            Total_Revenue=("Line_Amount", "sum"),
            Total_Orders=("InvoiceNo", "nunique"),
            Total_Units=("Quantity", "sum"),
            First_Purchase=("InvoiceDate", "min"),
            Last_Purchase=("InvoiceDate", "max")
        )
        .reset_index()
    )

    # Average revenue generated per order.
    customer_performance["Average_Order_Value"] = (
        customer_performance["Total_Revenue"]
        .div(
            customer_performance["Total_Orders"].replace(
                0, float("nan")
            )
        )
    )

    # Calculate recency using the latest date in the dataset.
    latest_date = df["InvoiceDate"].max()

    customer_performance["Recency_Days"] = (
        latest_date - customer_performance["Last_Purchase"]
    ).dt.days

    # Classify customers by purchase frequency.
    customer_performance["Customer_Type"] = (
        customer_performance["Total_Orders"]
        .gt(1)
        .map({
            True: "Repeat",
            False: "One-Time"
        })
    )

    # Sort customers by revenue.
    customer_performance = customer_performance.sort_values(
        "Total_Revenue",
        ascending=False
    ).reset_index(drop=True)

        # Customer value segmentation based on revenue ranking.
    customer_count = len(customer_performance)

    customer_performance["Customer_Percentile"] = (
        customer_performance["Total_Revenue"]
        .rank(method="first", ascending=False, pct=True)
    )

    customer_performance["Value_Segment"] = pd.cut(
        customer_performance["Customer_Percentile"],
        bins=[0, 0.10, 0.50, 1.00],
        labels=["High Value", "Medium Value", "Low Value"],
        include_lowest=True
    )

    # Purchase frequency segmentation.
    customer_performance["Frequency_Segment"] = pd.cut(
        customer_performance["Total_Orders"],
        bins=[0, 1, 5, 20, float("inf")],
        labels=[
            "One-Time",
            "Occasional",
            "Regular",
            "Frequent"
        ]
    )

    numeric_columns = [
        "Total_Revenue",
        "Average_Order_Value"
    ]

    customer_performance[numeric_columns] = (
        customer_performance[numeric_columns].round(2)
    )

    return customer_performance

def calculate_customer_segment_summary(customer_performance):
    """
    Summarise customer value and purchase frequency segments.
    """

    required_columns = [
        "CustomerID",
        "Total_Revenue",
        "Value_Segment",
        "Frequency_Segment"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in customer_performance.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if customer_performance.empty:
        raise ValueError("Customer dataset is empty.")

    total_revenue = customer_performance["Total_Revenue"].sum()

    # Summarise customer value segments.
    value_summary = (
        customer_performance.groupby(
            "Value_Segment",
            observed=True
        )
        .agg(
            Customers=("CustomerID", "count"),
            Revenue=("Total_Revenue", "sum")
        )
        .reset_index()
    )

    # Summarise purchase frequency segments.
    frequency_summary = (
        customer_performance.groupby(
            "Frequency_Segment",
            observed=True
        )
        .agg(
            Customers=("CustomerID", "count"),
            Revenue=("Total_Revenue", "sum")
        )
        .reset_index()
    )

    for summary in [value_summary, frequency_summary]:

        summary["Revenue_Share_Percentage"] = (
            summary["Revenue"]
            .div(total_revenue if total_revenue != 0 else float("nan"))
            .mul(100)
            .fillna(0)
        )

        summary["Average_Revenue_Per_Customer"] = (
            summary["Revenue"]
            .div(summary["Customers"].replace(0, float("nan")))
            .fillna(0)
        )

        summary[[
            "Revenue",
            "Revenue_Share_Percentage",
            "Average_Revenue_Per_Customer"
        ]] = summary[[
            "Revenue",
            "Revenue_Share_Percentage",
            "Average_Revenue_Per_Customer"
        ]].round(2)

    return value_summary, frequency_summary