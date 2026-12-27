
import logging
import pandas as pd


def validate_retail_data(df):

    logging.info("Starting Online Retail data validation.")

    required_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "CustomerID",
        "Country",
        "Transaction_Category",
        "Line_Amount"
    ]

    checks = {}

    # Check 1: Required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    checks["Required Columns"] = not missing_columns

    if missing_columns:
        logging.error(
            "Missing required columns: %s",
            missing_columns
        )

        print("\nRETAIL DATA VALIDATION")
        print("=" * 50)
        print("Required Columns: FAIL")
        print("Missing columns:", missing_columns)

        return False

    # Check 2: Empty dataset
    checks["Non-Empty Dataset"] = not df.empty

    if df.empty:
        logging.error("Retail dataset is empty.")

    # Check 3: Missing essential values
    essential_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "Country",
        "Transaction_Category",
        "Line_Amount"
    ]

    checks["Missing Essential Values"] = (
        not df[essential_columns].isnull().any().any()
    )

    # Check 4: Positive quantities
    checks["Positive Quantities"] = (
        pd.to_numeric(
            df["Quantity"], errors="coerce"
        ).gt(0).all()
    )

    # Check 5: Positive unit prices
    checks["Positive Unit Prices"] = (
        pd.to_numeric(
            df["UnitPrice"], errors="coerce"
        ).gt(0).all()
    )

    # Check 6: Valid invoice dates
    checks["Valid Invoice Dates"] = (
        pd.api.types.is_datetime64_any_dtype(
            df["InvoiceDate"]
        )
        and df["InvoiceDate"].notna().all()
    )

    # Check 7: Regular merchandise only
    checks["Regular Merchandise Only"] = (
        df["Transaction_Category"]
        .eq("Regular Merchandise")
        .all()
    )

    # Check 8: Revenue reconciliation
    expected_amount = (
        pd.to_numeric(
            df["Quantity"], errors="coerce"
        )
        * pd.to_numeric(
            df["UnitPrice"], errors="coerce"
        )
    )

    actual_amount = pd.to_numeric(
        df["Line_Amount"], errors="coerce"
    )

    checks["Revenue Reconciliation"] = (
        expected_amount.notna().all()
        and actual_amount.notna().all()
        and (
            expected_amount - actual_amount
        ).abs().lt(0.000001).all()
    )

    # Display results
    print("\nRETAIL DATA VALIDATION")
    print("=" * 50)

    for check_name, result in checks.items():

        status = "PASS" if result else "FAIL"

        print(f"{check_name}: {status}")

        if result:
            logging.info(
                "Retail validation passed: %s",
                check_name
            )
        else:
            logging.error(
                "Retail validation failed: %s",
                check_name
            )

    # Missing CustomerIDs are intentionally allowed.
    missing_customers = df["CustomerID"].isna().sum()

    print(
        f"\nMissing CustomerIDs allowed: {missing_customers:,}"
    )

    all_checks_passed = all(checks.values())

    if all_checks_passed:
        logging.info(
            "All Online Retail validation checks passed."
        )
    else:
        logging.error(
            "Online Retail validation failed."
        )

    return all_checks_passed
