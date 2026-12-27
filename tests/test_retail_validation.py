
import pandas as pd

from retail_validation import validate_retail_data


def create_sample_retail_data():

    return pd.DataFrame({
        "InvoiceNo": ["536365", "536366"],
        "StockCode": ["85123A", "71053"],
        "Description": [
            "WHITE HANGING HEART T-LIGHT HOLDER",
            "WHITE METAL LANTERN"
        ],
        "Quantity": [6, 4],
        "InvoiceDate": pd.to_datetime([
            "2010-12-01 08:26:00",
            "2010-12-01 08:30:00"
        ]),
        "UnitPrice": [2.55, 3.39],
        "CustomerID": [17850.0, None],
        "Country": [
            "United Kingdom",
            "United Kingdom"
        ],
        "Transaction_Category": [
            "Regular Merchandise",
            "Regular Merchandise"
        ],
        "Line_Amount": [15.30, 13.56]
    })


def test_validate_clean_retail_data():

    df = create_sample_retail_data()

    assert validate_retail_data(df) is True


def test_validate_retail_data_with_missing_column():

    df = create_sample_retail_data()

    df = df.drop(columns=["UnitPrice"])

    assert validate_retail_data(df) is False


def test_validate_retail_data_with_missing_description():

    df = create_sample_retail_data()

    df.loc[0, "Description"] = None

    assert validate_retail_data(df) is False


def test_validate_retail_data_with_negative_quantity():

    df = create_sample_retail_data()

    df.loc[0, "Quantity"] = -6

    assert validate_retail_data(df) is False


def test_validate_retail_data_with_zero_price():

    df = create_sample_retail_data()

    df.loc[0, "UnitPrice"] = 0

    assert validate_retail_data(df) is False


def test_validate_retail_data_with_incorrect_revenue():

    df = create_sample_retail_data()

    df.loc[0, "Line_Amount"] = 100

    assert validate_retail_data(df) is False


def test_validate_retail_data_with_empty_dataframe():

    df = create_sample_retail_data().iloc[0:0]

    assert validate_retail_data(df) is False


def test_validate_retail_data_allows_missing_customer_ids():

    df = create_sample_retail_data()

    df["CustomerID"] = None

    assert validate_retail_data(df) is True
