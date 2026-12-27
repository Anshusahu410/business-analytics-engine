from cli import parse_arguments
import logging
import config

from data_ingestion import (
    load_business_data,
    prepare_business_data
)
from validation import validate_data
from business_metrics import calculate_overall_performance
from ai_analysis import generate_ai_analysis
from reporting import save_reports


def fetch_selected_business_data():

    """
    Fetch data from the configured source:
    MySQL, CSV, or Excel.
    """

    data_source = config.DATA_SOURCE

    logging.info(
        "Selected data source: %s",
        data_source
    )

    # MySQL source
    if data_source == "mysql":

        from database import fetch_business_data

        return fetch_business_data()

    # CSV source
    elif data_source == "csv":

        raw_df = load_business_data(
            config.DATA_FILE_PATH
        )

        return prepare_business_data(raw_df)

    # Excel source
    elif data_source == "excel":

        excel_path = config.DATA_FILE_PATH.with_suffix(
            ".xlsx"
        )

        raw_df = load_business_data(
            excel_path
        )

        return prepare_business_data(raw_df)

    else:

        raise ValueError(
            f"Unsupported data source: {data_source}"
        )


def main():

    logging.info(
        "Starting automated business reporting."
    )

    try:

        # STEP 1: Fetch business data
        df = fetch_selected_business_data()

        if df is None or df.empty:

            logging.error(
                "No business data available. Stopping."
            )

            return

        print("\nCATEGORY-LEVEL BUSINESS DATA")
        print("=" * 60)
        print(df.to_string(index=False))


        # STEP 2: Validate data
        if not validate_data(df):

            logging.error(
                "Data validation failed. "
                "Report generation stopped."
            )

            return


        # STEP 3: Calculate business metrics
        overall_performance = (
            calculate_overall_performance(df)
        )

        print("\nOVERALL BUSINESS PERFORMANCE")
        print("=" * 60)

        for metric, value in overall_performance.items():

            print(f"{metric}: {value}")


        # STEP 4: Generate AI analysis
        combined_data = {

            "overall_performance": overall_performance,

            "category_performance": df.to_dict(
                orient="records"
            )

        }

        ai_report = None

        try:

            ai_report = generate_ai_analysis(
                combined_data
            )

            print("\nGEMINI AI BUSINESS ANALYSIS")
            print("=" * 60)
            print(ai_report)

        except Exception:

            logging.exception(
                "Gemini analysis failed. "
                "Continuing without AI analysis."
            )


        # STEP 5: Save reports
        save_reports(
            df,
            overall_performance,
            ai_report
        )


        logging.info(
            "Automated business reporting completed successfully."
        )

        print("\nAll reporting tasks completed successfully!")


    except Exception:

        logging.exception(
            "Unexpected error in main workflow."
        )

    finally:

        # Close database only when MySQL was selected
        if config.DATA_SOURCE == "mysql":

            from database import close_database

            close_database()


# APPLICATION ENTRY POINT

if __name__ == "__main__":

    args = parse_arguments()

    if args.mode == "business":
        main()

    elif args.mode == "retail":

        from retail_pipeline import run_retail_pipeline

        run_retail_pipeline()
