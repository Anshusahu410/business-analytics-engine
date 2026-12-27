
import logging


def validate_data(df):

    logging.info("Starting data quality validation.")

    checks = {}

    # Check 1: Missing values
    checks["Missing Values"] = (
        not df.isnull().any().any()
    )

    # Check 2: Negative values
    numeric_columns = [
        "Total_Products",
        "Units_Sold",
        "Total_Revenue",
        "Total_Cost"
    ]

    checks["Negative Values"] = not (
        df[numeric_columns] < 0
    ).any().any()

    # Check 3: Duplicate categories
    checks["Duplicate Categories"] = (
        not df["Category"].duplicated().any()
    )

    # Check 4: Gross Profit reconciliation
    expected_profit = (
        df["Total_Revenue"] - df["Total_Cost"]
    )

    checks["Gross Profit Reconciliation"] = (
        (expected_profit - df["Gross_Profit"])
        .abs()
        .lt(0.01)
        .all()
    )

    # Check 5: Gross Profit Margin validation
    expected_margin = (
        df["Gross_Profit"] /
        df["Total_Revenue"].where(
            df["Total_Revenue"] != 0
        )
    ) * 100

    expected_margin = (
        expected_margin.fillna(0).round(2)
    )

    checks["Gross Profit Margin"] = (
        expected_margin.eq(
            df["Gross_Profit_Margin"].round(2)
        ).all()
    )

    # Display validation results
    print("\nDATA QUALITY VALIDATION")
    print("=" * 50)

    for check_name, result in checks.items():

        status = "PASS" if result else "FAIL"

        print(f"{check_name}: {status}")

        if result:

            logging.info(
                "Data quality check passed: %s",
                check_name
            )

        else:

            logging.error(
                "Data quality check failed: %s",
                check_name
            )

    all_checks_passed = all(checks.values())

    if all_checks_passed:

        logging.info(
            "All data quality checks passed."
        )

    else:

        logging.error(
            "Data quality validation failed."
        )

    return all_checks_passed
