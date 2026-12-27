
import pandas as pd

import retail_pipeline


def test_run_retail_pipeline_success(tmp_path, monkeypatch):

    # Create a small sample CSV.
    sales_df = pd.DataFrame({
        "InvoiceNo": ["1001"],
        "StockCode": ["A"],
        "Description": ["PRODUCT A"],
        "Quantity": [2],
        "InvoiceDate": pd.to_datetime(["2011-01-01"]),
        "UnitPrice": [10.0],
        "CustomerID": [101],
        "Country": ["United Kingdom"],
        "Transaction_Category": ["Regular Merchandise"],
        "Line_Amount": [20.0]
    })

    data_path = tmp_path / "sales.csv"
    sales_df.to_csv(data_path, index=False)

    # Mock validation.
    monkeypatch.setattr(
        retail_pipeline,
        "validate_retail_data",
        lambda df: True
    )

    # Mock monthly and product analysis.
    sample_result = pd.DataFrame({
        "Result": [1]
    })

    monkeypatch.setattr(
        retail_pipeline,
        "calculate_monthly_performance",
        lambda df: sample_result
    )

    monkeypatch.setattr(
        retail_pipeline,
        "calculate_product_performance",
        lambda df: sample_result
    )

    # Mock customer analysis with the required CustomerID column.
    sample_customer_result = pd.DataFrame({
        "CustomerID": [101],
        "Total_Revenue": [20.0],
        "Total_Orders": [1]
    })

    monkeypatch.setattr(
        retail_pipeline,
        "calculate_customer_performance",
        lambda df: sample_customer_result
    )

    # Mock customer segment summaries.
    monkeypatch.setattr(
        retail_pipeline,
        "calculate_customer_segment_summary",
        lambda df: (sample_result, sample_result)
    )

    # Track report generation.
    reports_saved = []

    monkeypatch.setattr(
        retail_pipeline,
        "save_retail_reports",
        lambda *args: reports_saved.append(args)
    )

    # Execute pipeline.
    result = retail_pipeline.run_retail_pipeline(data_path)

    # Verify results.
    assert result is not None

    assert "monthly_performance" in result
    assert "product_performance" in result
    assert "customer_performance" in result
    assert "value_summary" in result
    assert "frequency_summary" in result

    assert len(reports_saved) == 1


def test_run_retail_pipeline_stops_when_validation_fails(
    tmp_path, monkeypatch
):

    # Create sample CSV.
    sales_df = pd.DataFrame({
        "InvoiceNo": ["1001"],
        "StockCode": ["A"],
        "Description": ["PRODUCT A"],
        "Quantity": [2],
        "InvoiceDate": pd.to_datetime(["2011-01-01"]),
        "UnitPrice": [10.0],
        "CustomerID": [101],
        "Country": ["United Kingdom"],
        "Transaction_Category": ["Regular Merchandise"],
        "Line_Amount": [20.0]
    })

    data_path = tmp_path / "sales.csv"
    sales_df.to_csv(data_path, index=False)

    # Force validation failure.
    monkeypatch.setattr(
        retail_pipeline,
        "validate_retail_data",
        lambda df: False
    )

    result = retail_pipeline.run_retail_pipeline(data_path)

    assert result is None
