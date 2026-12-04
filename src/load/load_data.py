import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

project_root = Path(__file__).resolve().parents[2]
load_dotenv(project_root / ".env")


def create_engine_from_env(prefix):
    connection_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv(f"{prefix}_DB_USER"),
        password=os.getenv(f"{prefix}_DB_PASSWORD"),
        host=os.getenv(f"{prefix}_DB_HOST"),
        port=int(os.getenv(f"{prefix}_DB_PORT")),
        database=os.getenv(f"{prefix}_DB_NAME"),
    )

    return create_engine(connection_url)


def main():
    source_engine = create_engine_from_env("SOURCE")
    warehouse_engine = create_engine_from_env("WAREHOUSE")

    tables = [
        "categories",
        "customers",
        "addresses",
        "products",
        "orders",
        "order_items",
        "payments",
    ]

    try:
        for table in tables:
            print(f"Loading {table}...")

            data = pd.read_sql(
                f"SELECT * FROM shop.{table}",
                source_engine
            )

            data.to_sql(
                table,
                warehouse_engine,
                schema="raw",
                if_exists="replace",
                index=False
            )

            print(f"{table}: {len(data)} records loaded successfully.")

        print("\nAll tables loaded into the warehouse!")

    except Exception as error:
        print("\nData loading failed.")
        print(error)

    finally:
        source_engine.dispose()
        warehouse_engine.dispose()


if __name__ == "__main__":
    main()