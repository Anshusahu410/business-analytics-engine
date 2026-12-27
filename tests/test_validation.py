
import pandas as pd

from validation import validate_data


def test_validate_data_with_clean_data():

    # Arrange
    df = pd.DataFrame({
        "Category": ["Electronics", "Furniture"],
        "Total_Products": [3, 2],
        "Units_Sold": [12, 5],
        "Total_Revenue": [100000, 50000],
        "Total_Cost": [70000, 35000],
        "Gross_Profit": [30000, 15000],
        "Gross_Profit_Margin": [30.00, 30.00]
    })

    # Act
    result = validate_data(df)

    # Assert
    assert result is True


def test_validate_data_with_duplicate_categories():

    # Arrange
    df = pd.DataFrame({
        "Category": ["Electronics", "Electronics"],
        "Total_Products": [3, 2],
        "Units_Sold": [12, 5],
        "Total_Revenue": [100000, 50000],
        "Total_Cost": [70000, 35000],
        "Gross_Profit": [30000, 15000],
        "Gross_Profit_Margin": [30.00, 30.00]
    })

    # Act
    result = validate_data(df)

    # Assert
    assert result is False


def test_validate_data_with_missing_values():

    # Arrange
    df = pd.DataFrame({
        "Category": ["Electronics", "Furniture"],
        "Total_Products": [3, 2],
        "Units_Sold": [12, 5],
        "Total_Revenue": [100000, None],
        "Total_Cost": [70000, 35000],
        "Gross_Profit": [30000, 15000],
        "Gross_Profit_Margin": [30.00, 30.00]
    })

    # Act
    result = validate_data(df)

    # Assert
    assert result is False


def test_validate_data_with_incorrect_gross_profit():

    # Arrange
    df = pd.DataFrame({
        "Category": ["Electronics", "Furniture"],
        "Total_Products": [3, 2],
        "Units_Sold": [12, 5],
        "Total_Revenue": [100000, 50000],
        "Total_Cost": [70000, 35000],
        "Gross_Profit": [35000, 15000],
        "Gross_Profit_Margin": [35.00, 30.00]
    })

    # Act
    result = validate_data(df)

    # Assert
    assert result is False


def test_validate_data_with_incorrect_margin():

    # Arrange
    df = pd.DataFrame({
        "Category": ["Electronics", "Furniture"],
        "Total_Products": [3, 2],
        "Units_Sold": [12, 5],
        "Total_Revenue": [100000, 50000],
        "Total_Cost": [70000, 35000],
        "Gross_Profit": [30000, 15000],
        "Gross_Profit_Margin": [35.00, 30.00]
    })

    # Act
    result = validate_data(df)

    # Assert
    assert result is False
