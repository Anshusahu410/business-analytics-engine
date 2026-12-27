import logging
from pathlib import Path


def save_retail_reports(
    monthly_performance,
    product_performance,
    customer_performance,
    value_summary,
    frequency_summary
):
    """
    Save Online Retail analysis results as CSV reports.
    """

    output_folder = Path(
        "data/real_world/exports"
    )

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    reports = {
        "retail_monthly_performance.csv": monthly_performance,
        "retail_product_performance.csv": product_performance,
        "retail_customer_performance.csv": customer_performance,
        "retail_customer_value_summary.csv": value_summary,
        "retail_customer_frequency_summary.csv": frequency_summary
    }

    for filename, dataframe in reports.items():

        file_path = output_folder / filename

        dataframe.to_csv(
            file_path,
            index=False
        )

        logging.info(
            "Retail report saved: %s",
            file_path
        )

    print("\nRETAIL REPORTS EXPORTED")
    print("=" * 50)

    for filename in reports:
        print(filename)

    return output_folder