
import pandas as pd
import pytest

from data_ingestion import prepare_business_data


def test_prepare_business_data():

    # Arrange
    raw_df = pd.DataFrame({
        "Product": [
            "Laptop", "Mobile", "Chair",
            "Table", "Monitor"
        ],
        "Category": [
            "Electronics", "Electronics",
            "Furniture", "Furniture",
            "Electronics"
        ],
        "Quantity": [5, 10, 8, 4, 6],
        "Unit_Price": [50000, 20000, 3000, 7000, 12000],
        "Unit_Cost": [42000, 15000, 2000, 5000, 9000]
    })

    # Act
    result = prepare_business_data(raw_df)

    # Assert
    assert result["Total_Products"].sum() == 5
    assert result["Units_Sold"].sum() == 33
    assert result["Total_Revenue"].sum() == 574000
    assert result["Total_Cost"].sum() == 450000
    assert result["Gross_Profit"].sum() == 124000

    assert result.loc[
        result["Category"] == "Furniture",
        "Gross_Profit_Margin"
    ].iloc[0] == 30.77


def test_prepare_business_data_with_missing_column():

    # Arrange
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Category": ["Electronics"],
        "Quantity": [5],
        "Unit_Price": [50000]
    })

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Missing required columns"
    ):
        prepare_business_data(df)

def test_prepare_business_data_with_missing_values():

    # Arrange
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Category": ["Electronics"],
        "Quantity": [5],
        "Unit_Price": [50000],
        "Unit_Cost": [None]
    })

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Input data contains missing values"
    ):
        prepare_business_data(df)

def test_prepare_business_data_with_missing_values():

    # Arrange
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Category": ["Electronics"],
        "Quantity": [5],
        "Unit_Price": [50000],
        "Unit_Cost": [None]
    })

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Input data contains missing values"
    ):
        prepare_business_data(df)