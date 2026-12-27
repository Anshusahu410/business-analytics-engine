
import pytest
import pandas as pd
import reporting


def test_save_reports_without_ai_analysis(monkeypatch, tmp_path):

    # Arrange
    monkeypatch.setattr(reporting, "REPORTS_FOLDER", tmp_path)

    df = pd.DataFrame({
        "Category": ["Electronics"],
        "Total_Revenue": [100000],
        "Total_Cost": [70000],
        "Gross_Profit": [30000],
        "Gross_Profit_Margin": [30.00]
    })

    overall_performance = {
        "Total_Revenue": 100000,
        "Total_Cost": 70000,
        "Gross_Profit": 30000,
        "Gross_Profit_Margin": 30.00
    }

    ai_report = None

    # Act
    reporting.save_reports(df, overall_performance, ai_report)

    # Assert
    csv_files = list(tmp_path.glob("*.csv"))
    txt_files = list(tmp_path.glob("*.txt"))

    assert len(csv_files) == 1
    assert len(txt_files) == 1

    report_content = txt_files[0].read_text(encoding="utf-8")

    assert "AI analysis unavailable." in report_content


def test_save_reports_with_ai_analysis(monkeypatch, tmp_path):

    # Arrange
    monkeypatch.setattr(reporting, "REPORTS_FOLDER", tmp_path)

    df = pd.DataFrame({
        "Category": ["Electronics"],
        "Total_Revenue": [100000],
        "Total_Cost": [70000],
        "Gross_Profit": [30000],
        "Gross_Profit_Margin": [30.00]
    })

    overall_performance = {
        "Total_Revenue": 100000,
        "Total_Cost": 70000,
        "Gross_Profit": 30000,
        "Gross_Profit_Margin": 30.00
    }

    ai_report = "Electronics generates the highest revenue."

    # Act
    reporting.save_reports(df, overall_performance, ai_report)

    # Assert
    txt_files = list(tmp_path.glob("*.txt"))

    assert len(txt_files) == 1

    report_content = txt_files[0].read_text(encoding="utf-8")

    assert ai_report in report_content


def test_save_reports_when_csv_generation_fails(monkeypatch, tmp_path):

    # Arrange
    monkeypatch.setattr(reporting, "REPORTS_FOLDER", tmp_path)

    class FakeDataFrame:

        def to_csv(self, filename, index=False):

            # Simulate a partially written temporary CSV file
            filename.write_text(
                "Incomplete CSV data",
                encoding="utf-8"
            )

            raise RuntimeError("Simulated CSV writing failure")

    df = FakeDataFrame()

    overall_performance = {
        "Total_Revenue": 100000,
        "Total_Cost": 70000,
        "Gross_Profit": 30000,
        "Gross_Profit_Margin": 30.00
    }

    # Act and Assert
    with pytest.raises(
        RuntimeError,
        match="Simulated CSV writing failure"
    ):
        reporting.save_reports(df, overall_performance, None)

    # Verify temporary file was cleaned up
    assert list(tmp_path.glob("*.tmp")) == []

    # Verify final CSV was not created
    assert list(tmp_path.glob("*.csv")) == []


def test_save_reports_when_txt_generation_fails(monkeypatch, tmp_path):

    # Arrange
    monkeypatch.setattr(reporting, "REPORTS_FOLDER", tmp_path)

    df = pd.DataFrame({
        "Category": ["Electronics"],
        "Total_Revenue": [100000],
        "Total_Cost": [70000],
        "Gross_Profit": [30000],
        "Gross_Profit_Margin": [30.00]
    })

    overall_performance = {
        "Total_Revenue": 100000,
        "Total_Cost": 70000,
        "Gross_Profit": 30000,
        "Gross_Profit_Margin": 30.00
    }

    def fake_json_dumps(data, indent=4):
        raise RuntimeError("Simulated TXT generation failure")

    monkeypatch.setattr(
        reporting.json,
        "dumps",
        fake_json_dumps
    )

    # Act and Assert
    with pytest.raises(
        RuntimeError,
        match="Simulated TXT generation failure"
    ):
        reporting.save_reports(df, overall_performance, None)

    # CSV should already have been saved successfully
    assert len(list(tmp_path.glob("*.csv"))) == 1

    # TXT temporary file should have been cleaned up
    assert list(tmp_path.glob("*.tmp")) == []

    # Final TXT should not exist
    assert list(tmp_path.glob("*.txt")) == []
