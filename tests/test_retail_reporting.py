import pandas as pd

from retail_reporting import save_retail_reports


def test_save_retail_reports(tmp_path, monkeypatch):

    monthly = pd.DataFrame({
        "Year": [2011],
        "Month": [1],
        "Total_Revenue": [1000]
    })

    products = pd.DataFrame({
        "StockCode": ["A"],
        "Total_Revenue": [1000]
    })

    customers = pd.DataFrame({
        "CustomerID": [101],
        "Total_Revenue": [1000]
    })

    value_summary = pd.DataFrame({
        "Value_Segment": ["High Value"],
        "Customers": [1],
        "Revenue": [1000]
    })

    frequency_summary = pd.DataFrame({
        "Frequency_Segment": ["Frequent"],
        "Customers": [1],
        "Revenue": [1000]
    })

    monkeypatch.chdir(tmp_path)

    output_folder = save_retail_reports(
        monthly,
        products,
        customers,
        value_summary,
        frequency_summary
    )

    expected_files = [
        "retail_monthly_performance.csv",
        "retail_product_performance.csv",
        "retail_customer_performance.csv",
        "retail_customer_value_summary.csv",
        "retail_customer_frequency_summary.csv"
    ]

    for filename in expected_files:
        assert (output_folder / filename).exists()


def test_save_retail_reports_preserves_data(tmp_path, monkeypatch):

    monthly = pd.DataFrame({
        "Year": [2011],
        "Month": [1],
        "Total_Revenue": [1250.50]
    })

    empty = pd.DataFrame()

    monkeypatch.chdir(tmp_path)

    output_folder = save_retail_reports(
        monthly,
        empty,
        empty,
        empty,
        empty
    )

    saved_data = pd.read_csv(
        output_folder / "retail_monthly_performance.csv"
    )

    assert saved_data.loc[0, "Total_Revenue"] == 1250.50