
import logging


def calculate_overall_performance(df):

    logging.info(
        "Calculating overall business performance."
    )

    total_revenue = df["Total_Revenue"].sum()

    total_cost = df["Total_Cost"].sum()

    total_profit = df["Gross_Profit"].sum()

    overall_margin = (
        (total_profit / total_revenue) * 100
        if total_revenue != 0
        else 0
    )

    overall_performance = {

        "Total_Revenue": round(
            float(total_revenue), 2
        ),

        "Total_Cost": round(
            float(total_cost), 2
        ),

        "Gross_Profit": round(
            float(total_profit), 2
        ),

        "Gross_Profit_Margin": round(
            float(overall_margin), 2
        )

    }

    logging.info(
        "Overall business performance calculated."
    )

    return overall_performance
