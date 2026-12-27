
import pandas as pd

from business_metrics import calculate_overall_performance


def test_calculate_overall_performance():

    # Arrange: Prepare sample business data
    df = pd.DataFrame({
        "Total_Revenue": [10000, 20000],
        "Total_Cost": [7000, 12000],
        "Gross_Profit": [3000, 8000]
    })

    # Act: Execute the function
    result = calculate_overall_performance(df)

    # Assert: Verify the expected output
    assert result["Total_Revenue"] == 30000
    assert result["Total_Cost"] == 19000
    assert result["Gross_Profit"] == 11000
    assert result["Gross_Profit_Margin"] == 36.67


def test_calculate_overall_performance_with_zero_revenue():

    # Arrange
    df = pd.DataFrame({
        "Total_Revenue": [0, 0],
        "Total_Cost": [0, 0],
        "Gross_Profit": [0, 0]
    })

    # Act
    result = calculate_overall_performance(df)

    # Assert
    assert result["Total_Revenue"] == 0
    assert result["Total_Cost"] == 0
    assert result["Gross_Profit"] == 0
    assert result["Gross_Profit_Margin"] == 0
