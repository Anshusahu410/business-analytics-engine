
import pandas as pd
import logging
from pathlib import Path


def load_business_data(file_path):

    try:

        file_path = Path(file_path)
        file_extension = file_path.suffix.lower()

        # Read CSV
        if file_extension == ".csv":

            df = pd.read_csv(file_path)

        # Read Excel
        elif file_extension in [".xlsx", ".xls"]:

            df = pd.read_excel(file_path)

        else:

            raise ValueError("Unsupported file format.")

        logging.info(
            "Successfully loaded file: %s",
            file_path
        )

        return df

    except FileNotFoundError:

        logging.exception(
            "File not found: %s",
            file_path
        )

        raise

    except ValueError:

        logging.exception(
            "Invalid file format: %s",
            file_path
        )

        raise

    except Exception:

        logging.exception(
            "Failed to read file: %s",
            file_path
        )

        raise


def prepare_business_data(df):

    """
    Convert raw sales transactions into category-level
    business performance data.
    """

    required_columns = [
        "Product",
        "Category",
        "Quantity",
        "Unit_Price",
        "Unit_Cost"
    ]

    # Check required columns
    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Work on a copy to preserve the original DataFrame
    df = df.copy()

    # Check missing values
    if df[required_columns].isnull().any().any():

        raise ValueError(
            "Input data contains missing values."
        )

    # Convert numeric columns
    numeric_columns = [
        "Quantity",
        "Unit_Price",
        "Unit_Cost"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="raise"
        )

    # Calculate row-level revenue and cost
    df["Total_Revenue"] = (
        df["Quantity"] * df["Unit_Price"]
    )

    df["Total_Cost"] = (
        df["Quantity"] * df["Unit_Cost"]
    )

    # Calculate category-level metrics
    business_data = (
        df.groupby("Category")
        .agg(
            Total_Products=("Product", "nunique"),
            Units_Sold=("Quantity", "sum"),
            Total_Revenue=("Total_Revenue", "sum"),
            Total_Cost=("Total_Cost", "sum")
        )
        .reset_index()
    )

    # Calculate gross profit
    business_data["Gross_Profit"] = (
        business_data["Total_Revenue"]
        - business_data["Total_Cost"]
    )

    # Calculate gross profit margin
    business_data["Gross_Profit_Margin"] = (
        business_data["Gross_Profit"]
        .div(
            business_data["Total_Revenue"].replace(0, float("nan"))
        )
        .mul(100)
        .fillna(0)
    )

    # Round financial values
    financial_columns = [
        "Total_Revenue",
        "Total_Cost",
        "Gross_Profit",
        "Gross_Profit_Margin"
    ]

    business_data[financial_columns] = (
        business_data[financial_columns].round(2)
    )

    logging.info(
        "Raw sales data successfully converted into category-level data."
    )

    return business_data
