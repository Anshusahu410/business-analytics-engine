
import pandas as pd
import pytest

from retail_analysis import (
    calculate_monthly_performance,
    calculate_product_performance,
    calculate_customer_performance,
    calculate_customer_segment_summary
)
def create_sample_sales_data():

    return pd.DataFrame({
        "InvoiceNo": ["1001", "1001", "1002", "1003"],
        "StockCode": ["A", "B", "A", "C"],
        "Quantity": [2, 3, 4, 5],
        "InvoiceDate": pd.to_datetime([
            "2011-01-05",
            "2011-01-05",
            "2011-01-15",
            "2011-02-05"
        ]),
        "CustomerID": [101, 101, 102, None],
        "Line_Amount": [20, 30, 40, 50]
    })


def test_calculate_monthly_performance():

    df = create_sample_sales_data()

    result = calculate_monthly_performance(df)

    assert len(result) == 2

    january = result.iloc[0]
    february = result.iloc[1]

    assert january["Total_Revenue"] == 90
    assert january["Total_Units"] == 9
    assert january["Total_Orders"] == 2
    assert january["Total_Customers"] == 2
    assert january["Total_Products"] == 2

    assert january["Average_Order_Value"] == 45
    assert january["Revenue_Per_Unit"] == 10

    assert february["Total_Revenue"] == 50
    assert february["Revenue_Growth_Percentage"] == pytest.approx(
        -44.4444, abs=0.01
    )


def test_calculate_monthly_performance_with_missing_column():

    df = create_sample_sales_data()

    df = df.drop(columns=["Line_Amount"])

    with pytest.raises(ValueError, match="Missing required columns"):
        calculate_monthly_performance(df)


def test_calculate_monthly_performance_with_empty_data():

    df = create_sample_sales_data().iloc[0:0]

    with pytest.raises(ValueError, match="Sales dataset is empty"):
        calculate_monthly_performance(df)


def test_calculate_monthly_performance_with_invalid_date_type():

    df = create_sample_sales_data()

    df["InvoiceDate"] = df["InvoiceDate"].astype(str)

    with pytest.raises(ValueError, match="InvoiceDate must be a datetime"):
        calculate_monthly_performance(df)





def create_sample_product_data():

    return pd.DataFrame({
        "StockCode": ["A", "A", "B", "C"],
        "Description": [
            "PRODUCT A",
            "PRODUCT A",
            "PRODUCT B",
            "PRODUCT C"
        ],
        "InvoiceNo": ["1001", "1002", "1001", "1003"],
        "Quantity": [10, 5, 4, 2],
        "Line_Amount": [100, 50, 80, 40]
    })


def test_calculate_product_performance():

    df = create_sample_product_data()

    result = calculate_product_performance(df)

    assert len(result) == 3

    product_a = result[result["StockCode"] == "A"].iloc[0]

    assert product_a["Total_Revenue"] == 150
    assert product_a["Total_Units"] == 15
    assert product_a["Total_Orders"] == 2
    assert product_a["Average_Selling_Price"] == 10


def test_product_revenue_contribution():

    df = create_sample_product_data()

    result = calculate_product_performance(df)

    total_contribution = (
        result["Revenue_Contribution_Percentage"].sum()
    )

    assert total_contribution == pytest.approx(100.0, abs=0.000001)

def test_product_revenue_ranking():

    df = create_sample_product_data()

    result = calculate_product_performance(df)

    assert result.iloc[0]["StockCode"] == "A"
    assert result.iloc[0]["Revenue_Rank"] == 1


def test_product_performance_with_missing_column():

    df = create_sample_product_data()

    df = df.drop(columns=["StockCode"])

    with pytest.raises(ValueError, match="Missing required columns"):
        calculate_product_performance(df)


def test_product_performance_with_empty_data():

    df = create_sample_product_data().iloc[0:0]

    with pytest.raises(ValueError, match="Sales dataset is empty"):
        calculate_product_performance(df)
def create_sample_customer_data():

    return pd.DataFrame({
        "CustomerID": [101, 101, 102, 103, None],
        "InvoiceNo": ["1001", "1002", "1003", "1004", "1005"],
        "InvoiceDate": pd.to_datetime([
            "2011-01-01",
            "2011-01-10",
            "2011-01-05",
            "2011-01-15",
            "2011-01-20"
        ]),
        "Quantity": [2, 3, 4, 5, 6],
        "Line_Amount": [20, 30, 40, 50, 60]
    })


def test_calculate_customer_performance():

    df = create_sample_customer_data()

    result = calculate_customer_performance(df)

    assert len(result) == 3

    customer_101 = result[result["CustomerID"] == 101].iloc[0]

    assert customer_101["Total_Revenue"] == 50
    assert customer_101["Total_Orders"] == 2
    assert customer_101["Total_Units"] == 5
    assert customer_101["Average_Order_Value"] == 25
    assert customer_101["Customer_Type"] == "Repeat"


def test_customer_one_time_classification():

    df = create_sample_customer_data()

    result = calculate_customer_performance(df)

    customer_102 = result[result["CustomerID"] == 102].iloc[0]

    assert customer_102["Customer_Type"] == "One-Time"


def test_customer_recency_calculation():

    df = create_sample_customer_data()

    result = calculate_customer_performance(df)

    customer_101 = result[result["CustomerID"] == 101].iloc[0]

    assert customer_101["Recency_Days"] == 5


def test_customer_missing_ids_are_excluded():

    df = create_sample_customer_data()

    result = calculate_customer_performance(df)

    assert result["CustomerID"].isna().sum() == 0
    assert len(result) == 3


def test_customer_performance_with_missing_column():

    df = create_sample_customer_data()

    df = df.drop(columns=["CustomerID"])

    with pytest.raises(ValueError, match="Missing required columns"):
        calculate_customer_performance(df)


def test_customer_performance_with_empty_data():

    df = create_sample_customer_data().iloc[0:0]

    with pytest.raises(ValueError, match="Sales dataset is empty"):
        calculate_customer_performance(df)


def test_customer_performance_with_invalid_date_type():

    df = create_sample_customer_data()

    df["InvoiceDate"] = df["InvoiceDate"].astype(str)

    with pytest.raises(ValueError, match="InvoiceDate must be a datetime"):
        calculate_customer_performance(df)

def test_customer_value_segmentation():

    df = pd.DataFrame({
        "CustomerID": range(101, 111),
        "InvoiceNo": [str(i) for i in range(1001, 1011)],
        "InvoiceDate": pd.to_datetime(
            ["2011-01-01"] * 10
        ),
        "Quantity": [10] * 10,
        "Line_Amount": [
            1000, 900, 800, 700, 600,
            500, 400, 300, 200, 100
        ]
    })

    result = calculate_customer_performance(df)

    assert "Value_Segment" in result.columns

    segment_counts = (
        result["Value_Segment"]
        .astype(str)
        .value_counts()
    )

    assert segment_counts["High Value"] == 1
    assert segment_counts["Medium Value"] == 4
    assert segment_counts["Low Value"] == 5

def test_customer_frequency_segmentation():

    df = create_sample_customer_data()

    result = calculate_customer_performance(df)

    assert "Frequency_Segment" in result.columns

    customer_101 = result[
        result["CustomerID"] == 101
    ].iloc[0]

    customer_102 = result[
        result["CustomerID"] == 102
    ].iloc[0]

    assert customer_101["Frequency_Segment"] == "Occasional"
    assert customer_102["Frequency_Segment"] == "One-Time"
def test_customer_segment_summary():

    df = create_sample_customer_data()

    customer_result = calculate_customer_performance(df)

    value_summary, frequency_summary = (
        calculate_customer_segment_summary(customer_result)
    )

    assert len(value_summary) == 2
    assert len(frequency_summary) == 2

    assert "Revenue_Share_Percentage" in value_summary.columns
    assert "Average_Revenue_Per_Customer" in frequency_summary.columns

    assert value_summary["Revenue_Share_Percentage"].sum() == pytest.approx(
        100.0
    )


def test_customer_segment_summary_with_empty_data():

    df = create_sample_customer_data()

    customer_result = calculate_customer_performance(df)

    empty_result = customer_result.iloc[0:0]

    with pytest.raises(ValueError, match="Customer dataset is empty"):
        calculate_customer_segment_summary(empty_result)