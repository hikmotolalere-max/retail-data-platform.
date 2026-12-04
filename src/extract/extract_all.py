import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

project_root = Path(__file__).resolve().parents[2]
load_dotenv(project_root / ".env")


def create_source_engine():
    connection_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("SOURCE_DB_USER"),
        password=os.getenv("SOURCE_DB_PASSWORD"),
        host=os.getenv("SOURCE_DB_HOST"),
        port=int(os.getenv("SOURCE_DB_PORT")),
        database=os.getenv("SOURCE_DB_NAME"),
    )

    return create_engine(connection_url)


def extract_table(engine, table_name):
    query = f"SELECT * FROM shop.{table_name}"

    data = pd.read_sql(query, engine)

    print(f"{table_name}: {len(data)} records extracted")

    return data


def main():
    tables = [
        "categories",
        "customers",
        "addresses",
        "products",
        "orders",
        "order_items",
        "payments",
    ]

    source_engine = create_source_engine()

    try:
        extracted_data = {}

        for table in tables:
            extracted_data[table] = extract_table(
                source_engine,
                table
            )

        print("\nAll tables extracted successfully!")

    except Exception as error:
        print("\nData extraction failed.")
        print(error)

    finally:
        source_engine.dispose()


if __name__ == "__main__":
    main()