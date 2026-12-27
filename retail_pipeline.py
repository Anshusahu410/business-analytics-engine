import logging
from pathlib import Path

import pandas as pd

from retail_validation import validate_retail_data
from retail_analysis import (
    calculate_monthly_performance,
    calculate_product_performance,
    calculate_customer_performance,
    calculate_customer_segment_summary
)
from retail_reporting import save_retail_reports


BASE_DIR = Path(__file__).resolve().parent

RETAIL_DATA_PATH = (
    BASE_DIR
    / "data"
    / "real_world"
    / "analysis_ready_sales.csv"
)


def run_retail_pipeline(data_path=None):
    """
    Execute the complete Online Retail analysis workflow.
    """

    logging.info("Starting Online Retail analysis pipeline.")

    if data_path is None:
        data_path = RETAIL_DATA_PATH

    try:
        # STEP 1: Load retail data
        print("\nLOADING ONLINE RETAIL DATA")
        print("=" * 60)

        sales_df = pd.read_csv(
            data_path,
            dtype={
                "InvoiceNo": "string",
                "StockCode": "string"
            },
            parse_dates=["InvoiceDate"],
            low_memory=False
        )

        print(f"Records loaded: {len(sales_df):,}")

        # STEP 2: Validate retail data
        if not validate_retail_data(sales_df):
            logging.error(
                "Retail data validation failed. Pipeline stopped."
            )
            return None

        # STEP 3: Calculate monthly performance
        monthly_performance = calculate_monthly_performance(
            sales_df
        )

        # STEP 4: Calculate product performance
        product_performance = calculate_product_performance(
            sales_df
        )

        # STEP 5: Calculate customer performance
        customer_performance = calculate_customer_performance(
            sales_df
        )

        # STEP 6: Calculate customer segment summaries
        value_summary, frequency_summary = (
            calculate_customer_segment_summary(
                customer_performance
            )
        )

        # STEP 7: Display key business metrics
        print("\nRETAIL BUSINESS SUMMARY")
        print("=" * 60)

        print(
            "Total Revenue: £{:,.2f}".format(
                sales_df["Line_Amount"].sum()
            )
        )

        print(
            "Total Units: {:,}".format(
                sales_df["Quantity"].sum()
            )
        )

        print(
            "Total Orders: {:,}".format(
                sales_df["InvoiceNo"].nunique()
            )
        )

        print(
            "Identified Customers: {:,}".format(
                customer_performance["CustomerID"].nunique()
            )
        )

        print("\nCUSTOMER VALUE SEGMENTS")
        print(value_summary.to_string(index=False))

        print("\nPURCHASE FREQUENCY SEGMENTS")
        print(frequency_summary.to_string(index=False))

        # STEP 8: Export reports
        save_retail_reports(
            monthly_performance,
            product_performance,
            customer_performance,
            value_summary,
            frequency_summary
        )

        logging.info(
            "Online Retail analysis pipeline completed successfully."
        )

        print("\nRETAIL ANALYSIS COMPLETED SUCCESSFULLY!")

        return {
            "monthly_performance": monthly_performance,
            "product_performance": product_performance,
            "customer_performance": customer_performance,
            "value_summary": value_summary,
            "frequency_summary": frequency_summary
        }

    except Exception:
        logging.exception(
            "Unexpected error in Online Retail analysis pipeline."
        )
        raise