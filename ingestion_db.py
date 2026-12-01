
import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine("sqlite:///inventory.db")


def ingest_db(df, table_name, engine):
    """Insert a DataFrame into a SQLite table."""
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)


def load_raw_data():
    """Load the six required raw CSV files into SQLite."""

    start = time.time()

    required_files = [
        "begin_inventory.csv",
        "end_inventory.csv",
        "purchases.csv",
        "purchase_prices.csv",
        "sales.csv",
        "vendor_invoice.csv"
    ]

    for file in required_files:
        file_path = os.path.join("data", file)

        if not os.path.exists(file_path):
            raise FileNotFoundError(
                f"Required dataset file not found: {file_path}"
            )

        logging.info(f"Ingesting {file} into database")

        df = pd.read_csv(file_path)
        ingest_db(df, file[:-4], engine)

    end = time.time()
    total_time = (end - start) / 60

    logging.info("--------------Ingestion Complete------------")
    logging.info(f"Total Time Taken: {total_time} minutes")


if __name__ == "__main__":
    load_raw_data()
