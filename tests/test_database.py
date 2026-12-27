
import pandas as pd
import database

from contextlib import nullcontext


def test_fetch_business_data_success(monkeypatch):

    # Arrange
    sample_data = pd.DataFrame({
        "Category": ["Electronics"],
        "Total_Products": [3],
        "Units_Sold": [12],
        "Total_Revenue": [100000],
        "Total_Cost": [70000],
        "Gross_Profit": [30000]
    })

    monkeypatch.setattr(
        database.engine,
        "connect",
        lambda: nullcontext(None)
    )

    def fake_read_sql_query(query, connection):
        return sample_data.copy()

    monkeypatch.setattr(
        database.pd,
        "read_sql_query",
        fake_read_sql_query
    )

    # Act
    result = database.fetch_business_data()

    # Assert
    assert result is not None
    assert len(result) == 1
    assert result.iloc[0]["Gross_Profit_Margin"] == 30.00


def test_fetch_business_data_when_database_fails(monkeypatch):

    # Arrange
    monkeypatch.setattr(
        database.engine,
        "connect",
        lambda: nullcontext(None)
    )

    def fake_read_sql_query(query, connection):
        raise RuntimeError("Simulated database connection failure")

    monkeypatch.setattr(
        database.pd,
        "read_sql_query",
        fake_read_sql_query
    )

    # Act
    result = database.fetch_business_data()

    # Assert
    assert result is None


def test_fetch_business_data_when_no_data_returned(monkeypatch):

    # Arrange
    empty_data = pd.DataFrame()

    monkeypatch.setattr(
        database.engine,
        "connect",
        lambda: nullcontext(None)
    )

    def fake_read_sql_query(query, connection):
        return empty_data

    monkeypatch.setattr(
        database.pd,
        "read_sql_query",
        fake_read_sql_query
    )

    # Act
    result = database.fetch_business_data()

    # Assert
    assert result is None


def test_fetch_business_data_with_zero_revenue(monkeypatch):

    # Arrange
    sample_data = pd.DataFrame({
        "Category": ["Electronics"],
        "Total_Products": [3],
        "Units_Sold": [0],
        "Total_Revenue": [0],
        "Total_Cost": [0],
        "Gross_Profit": [0]
    })

    monkeypatch.setattr(
        database.engine,
        "connect",
        lambda: nullcontext(None)
    )

    def fake_read_sql_query(query, connection):
        return sample_data.copy()

    monkeypatch.setattr(
        database.pd,
        "read_sql_query",
        fake_read_sql_query
    )

    # Act
    result = database.fetch_business_data()

    # Assert
    assert result is not None
    assert result.iloc[0]["Gross_Profit_Margin"] == 0.00


def test_close_database(monkeypatch):

    # Arrange
    dispose_called = {"value": False}

    def fake_dispose():
        dispose_called["value"] = True

    monkeypatch.setattr(
        database.engine,
        "dispose",
        fake_dispose
    )

    # Act
    database.close_database()

    # Assert
    assert dispose_called["value"] is True
