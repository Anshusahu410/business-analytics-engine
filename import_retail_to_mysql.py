
import pandas as pd
import mysql.connector
from pathlib import Path
from config import MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE

# File location
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "real_world" / "exports" / "retail_sql_import.csv"

# Import settings
BATCH_SIZE = 5000

def import_retail_data():

    print("Reading CSV file...")

    df = pd.read_csv(
        CSV_PATH,
        dtype={
            "InvoiceNo": "string",
            "StockCode": "string",
            "CustomerID": "string"
        },
        parse_dates=["InvoiceDate"]
    )

    df = df.astype(object).where(pd.notna(df), None)

    print(f"Total records: {len(df):,}")

    connection = mysql.connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database="online_retail_analytics"
    )

    cursor = connection.cursor()

    insert_query = """
        INSERT INTO retail_transactions (
            InvoiceNo,
            StockCode,
            Description,
            Quantity,
            InvoiceDate,
            UnitPrice,
            CustomerID,
            Country,
            Line_Amount
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    total_inserted = 0

    try:
        for start in range(0, len(df), BATCH_SIZE):

            batch = df.iloc[start:start + BATCH_SIZE]

            records = list(
                batch[
                    [
                        "InvoiceNo",
                        "StockCode",
                        "Description",
                        "Quantity",
                        "InvoiceDate",
                        "UnitPrice",
                        "CustomerID",
                        "Country",
                        "Line_Amount"
                    ]
                ].itertuples(index=False, name=None)
            )

            cursor.executemany(insert_query, records)
            connection.commit()

            total_inserted += len(records)

            print(f"Imported: {total_inserted:,} / {len(df):,}")

        print("\nImport completed successfully!")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    import_retail_data()
