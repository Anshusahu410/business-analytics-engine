
import pytest
import pandas as pd
import data_ingestion


def test_load_csv_success(tmp_path):

    # Arrange
    file_path = tmp_path / "sales.csv"

    df = pd.DataFrame({
        "Product": ["Laptop", "Mobile"],
        "Quantity": [5, 10],
        "Unit_Price": [50000, 20000]
    })

    df.to_csv(file_path, index=False)

    # Act
    result = data_ingestion.load_business_data(file_path)

    # Assert
    assert len(result) == 2
    assert result.iloc[0]["Product"] == "Laptop"


def test_load_excel_success(tmp_path):

    # Arrange
    file_path = tmp_path / "sales.xlsx"

    df = pd.DataFrame({
        "Product": ["Laptop", "Mobile"],
        "Quantity": [5, 10],
        "Unit_Price": [50000, 20000]
    })

    df.to_excel(file_path, index=False)

    # Act
    result = data_ingestion.load_business_data(file_path)

    # Assert
    assert len(result) == 2
    assert result.iloc[0]["Product"] == "Laptop"


def test_load_business_data_when_file_not_found():

    # Act and Assert
    with pytest.raises(FileNotFoundError):

        data_ingestion.load_business_data(
            "data/unknown.csv"
        )


def test_load_business_data_with_unsupported_format():

    # Act and Assert
    with pytest.raises(
        ValueError,
        match="Unsupported file format"
    ):

        data_ingestion.load_business_data(
            "data/sales.txt"
        )


def test_load_business_data_when_unexpected_error_occurs(
    monkeypatch,
    tmp_path
):

    # Arrange
    file_path = tmp_path / "sales.csv"

    def fake_read_csv(path):
        raise RuntimeError("Simulated file reading failure")

    monkeypatch.setattr(
        data_ingestion.pd,
        "read_csv",
        fake_read_csv
    )

    # Act and Assert
    with pytest.raises(
        RuntimeError,
        match="Simulated file reading failure"
    ):

        data_ingestion.load_business_data(file_path)
