import pytest
import sys
import types

import pandas as pd
import main


def create_sample_data():

    return pd.DataFrame({
        "Category": ["Electronics"],
        "Total_Revenue": [100000],
        "Total_Cost": [70000],
        "Gross_Profit": [30000],
        "Gross_Profit_Margin": [30.00]
    })


def test_mysql_source_selection(monkeypatch):

    # Arrange
    expected_data = create_sample_data()

    monkeypatch.setattr(
        main.config,
        "DATA_SOURCE",
        "mysql"
    )

    fake_database = types.ModuleType("database")

    fake_database.fetch_business_data = (
        lambda: expected_data
    )

    monkeypatch.setitem(
        sys.modules,
        "database",
        fake_database
    )

    # Act
    result = main.fetch_selected_business_data()

    # Assert
    pd.testing.assert_frame_equal(
        result,
        expected_data
    )


def test_csv_source_selection(monkeypatch, tmp_path):

    # Arrange
    raw_data = pd.DataFrame({
        "Product": ["Laptop"],
        "Category": ["Electronics"],
        "Quantity": [5],
        "Unit_Price": [50000],
        "Unit_Cost": [42000]
    })

    expected_data = create_sample_data()

    csv_path = tmp_path / "sales.csv"

    monkeypatch.setattr(
        main.config,
        "DATA_SOURCE",
        "csv"
    )

    monkeypatch.setattr(
        main.config,
        "DATA_FILE_PATH",
        csv_path
    )

    loaded_paths = []
    transformed_data = []

    def fake_loader(path):

        loaded_paths.append(path)

        return raw_data

    def fake_transform(df):

        transformed_data.append(df)

        return expected_data

    monkeypatch.setattr(
        main,
        "load_business_data",
        fake_loader
    )

    monkeypatch.setattr(
        main,
        "prepare_business_data",
        fake_transform
    )

    # Act
    result = main.fetch_selected_business_data()

    # Assert
    assert loaded_paths == [csv_path]

    assert transformed_data[0] is raw_data

    pd.testing.assert_frame_equal(
        result,
        expected_data
    )


def test_excel_source_selection(monkeypatch, tmp_path):

    # Arrange
    raw_data = pd.DataFrame({
        "Product": ["Laptop"],
        "Category": ["Electronics"],
        "Quantity": [5],
        "Unit_Price": [50000],
        "Unit_Cost": [42000]
    })

    expected_data = create_sample_data()

    base_path = tmp_path / "sales.csv"
    expected_excel_path = tmp_path / "sales.xlsx"

    monkeypatch.setattr(
        main.config,
        "DATA_SOURCE",
        "excel"
    )

    monkeypatch.setattr(
        main.config,
        "DATA_FILE_PATH",
        base_path
    )

    loaded_paths = []
    transformed_data = []

    def fake_loader(path):

        loaded_paths.append(path)

        return raw_data

    def fake_transform(df):

        transformed_data.append(df)

        return expected_data

    monkeypatch.setattr(
        main,
        "load_business_data",
        fake_loader
    )

    monkeypatch.setattr(
        main,
        "prepare_business_data",
        fake_transform
    )

    # Act
    result = main.fetch_selected_business_data()

    # Assert
    assert loaded_paths == [expected_excel_path]

    assert transformed_data[0] is raw_data

    pd.testing.assert_frame_equal(
        result,
        expected_data
    )

def test_unsupported_data_source_selection(monkeypatch):

    # Arrange
    monkeypatch.setattr(
        main.config,
        "DATA_SOURCE",
        "unsupported"
    )

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Unsupported data source: unsupported"
    ):
        main.fetch_selected_business_data()