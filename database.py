
import logging

import pandas as pd
from sqlalchemy import create_engine, URL, text

from config import (
    MYSQL_PASSWORD,
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_DATABASE
)


# Create SQLAlchemy engine
database_url = URL.create(
    drivername="mysql+pymysql",
    username=MYSQL_USER,
    password=MYSQL_PASSWORD,
    host=MYSQL_HOST,
    port=MYSQL_PORT,
    database=MYSQL_DATABASE
)

engine = create_engine(
    database_url,
    pool_pre_ping=True
)

logging.info("Database engine created successfully.")


# Fetch category-level business data
def fetch_business_data():

    query = """
        SELECT
            p.Category,

            COUNT(DISTINCT p.Product_ID)
                AS Total_Products,

            SUM(od.Quantity)
                AS Units_Sold,

            SUM(od.Quantity * od.Unit_Price)
                AS Total_Revenue,

            SUM(od.Quantity * od.Unit_Cost)
                AS Total_Cost,

            SUM(
                od.Quantity * (od.Unit_Price - od.Unit_Cost)
            ) AS Gross_Profit

        FROM Products p

        JOIN Order_Details od
            ON p.Product_ID = od.Product_ID

        JOIN Orders o
            ON od.Order_ID = o.Order_ID

        WHERE o.Order_Status = 'Completed'

        GROUP BY p.Category

        ORDER BY Total_Revenue DESC;
    """

    try:

        logging.info("Fetching business data from MySQL.")

        with engine.connect() as connection:

            df = pd.read_sql_query(
                text(query),
                connection
            )

        if df.empty:

            logging.warning("No business data returned.")

            return None

        logging.info(
            "Successfully fetched %s records.",
            len(df)
        )

        # Calculate Gross Profit Margin
        df["Gross_Profit_Margin"] = (
            df["Gross_Profit"] /
            df["Total_Revenue"].where(
                df["Total_Revenue"] != 0
            )
        ) * 100

        df["Gross_Profit_Margin"] = (
            df["Gross_Profit_Margin"]
            .fillna(0)
            .round(2)
        )

        return df

    except Exception:

        logging.exception(
            "Failed to fetch business data."
        )

        return None


# Close database engine
def close_database():

    engine.dispose()

    logging.info("Database engine disposed.")
