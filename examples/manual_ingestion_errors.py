
from data_ingestion import load_business_data

try:

    df = load_business_data("data/sales.txt")

    print(df)

except FileNotFoundError:

    print("The requested file does not exist.")

except ValueError as error:

    print("Unsupported format:", error)

except Exception as error:

    print("Unexpected error:", error)
