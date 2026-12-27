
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


def create_sample_performance():

    return {
        "Total_Revenue": 100000,
        "Total_Cost": 70000,
        "Gross_Profit": 30000,
        "Gross_Profit_Margin": 30.00
    }


def setup_file_source(monkeypatch):

    # Use CSV mode to avoid database initialization and cleanup
    monkeypatch.setattr(
        main.config,
        "DATA_SOURCE",
        "csv"
    )


def test_main_continues_when_ai_fails(monkeypatch):

    # Arrange
    sample_data = create_sample_data()
    overall_performance = create_sample_performance()

    saved_reports = []

    setup_file_source(monkeypatch)

    monkeypatch.setattr(
        main,
        "fetch_selected_business_data",
        lambda: sample_data
    )

    monkeypatch.setattr(
        main,
        "validate_data",
        lambda df: True
    )

    monkeypatch.setattr(
        main,
        "calculate_overall_performance",
        lambda df: overall_performance
    )

    def fake_ai(data):
        raise RuntimeError("Gemini API failed")

    monkeypatch.setattr(
        main,
        "generate_ai_analysis",
        fake_ai
    )

    def fake_save_reports(df, performance, ai_report):

        saved_reports.append({
            "data": df,
            "performance": performance,
            "ai_report": ai_report
        })

    monkeypatch.setattr(
        main,
        "save_reports",
        fake_save_reports
    )

    # Act
    main.main()

    # Assert
    assert len(saved_reports) == 1
    assert saved_reports[0]["ai_report"] is None


def test_main_stops_when_validation_fails(monkeypatch):

    # Arrange
    sample_data = create_sample_data()

    calls = {
        "ai": 0,
        "reports": 0
    }

    setup_file_source(monkeypatch)

    monkeypatch.setattr(
        main,
        "fetch_selected_business_data",
        lambda: sample_data
    )

    monkeypatch.setattr(
        main,
        "validate_data",
        lambda df: False
    )

    def fake_ai(data):
        calls["ai"] += 1

    def fake_reports(df, performance, ai_report):
        calls["reports"] += 1

    monkeypatch.setattr(
        main,
        "generate_ai_analysis",
        fake_ai
    )

    monkeypatch.setattr(
        main,
        "save_reports",
        fake_reports
    )

    # Act
    main.main()

    # Assert
    assert calls["ai"] == 0
    assert calls["reports"] == 0


def test_main_stops_when_no_business_data(monkeypatch):

    # Arrange
    calls = {
        "validation": 0,
        "reports": 0
    }

    setup_file_source(monkeypatch)

    monkeypatch.setattr(
        main,
        "fetch_selected_business_data",
        lambda: None
    )

    def fake_validation(df):
        calls["validation"] += 1
        return True

    def fake_reports(df, performance, ai_report):
        calls["reports"] += 1

    monkeypatch.setattr(
        main,
        "validate_data",
        fake_validation
    )

    monkeypatch.setattr(
        main,
        "save_reports",
        fake_reports
    )

    # Act
    main.main()

    # Assert
    assert calls["validation"] == 0
    assert calls["reports"] == 0


def test_main_with_successful_ai_analysis(monkeypatch):

    # Arrange
    sample_data = create_sample_data()
    overall_performance = create_sample_performance()

    ai_report = "Electronics is the highest revenue category."

    saved_reports = []

    setup_file_source(monkeypatch)

    monkeypatch.setattr(
        main,
        "fetch_selected_business_data",
        lambda: sample_data
    )

    monkeypatch.setattr(
        main,
        "validate_data",
        lambda df: True
    )

    monkeypatch.setattr(
        main,
        "calculate_overall_performance",
        lambda df: overall_performance
    )

    monkeypatch.setattr(
        main,
        "generate_ai_analysis",
        lambda data: ai_report
    )

    def fake_save_reports(df, performance, analysis):

        saved_reports.append({
            "data": df,
            "performance": performance,
            "ai_report": analysis
        })

    monkeypatch.setattr(
        main,
        "save_reports",
        fake_save_reports
    )

    # Act
    main.main()

    # Assert
    assert len(saved_reports) == 1
    assert saved_reports[0]["ai_report"] == ai_report


def test_main_handles_unexpected_error(monkeypatch):

    # Arrange
    calls = {
        "close_database": 0
    }

    monkeypatch.setattr(
        main.config,
        "DATA_SOURCE",
        "mysql"
    )

    def fake_fetch():
        raise RuntimeError("Unexpected database error")

    monkeypatch.setattr(
        main,
        "fetch_selected_business_data",
        fake_fetch
    )

    # Fake database module for the lazy cleanup import
    fake_database = types.ModuleType("database")

    def fake_close():
        calls["close_database"] += 1

    fake_database.close_database = fake_close

    monkeypatch.setitem(
        sys.modules,
        "database",
        fake_database
    )

    # Act
    main.main()

    # Assert
    assert calls["close_database"] == 1
