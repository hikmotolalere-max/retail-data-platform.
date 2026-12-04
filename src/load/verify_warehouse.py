import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

project_root = Path(__file__).resolve().parents[2]
load_dotenv(project_root / ".env")


connection_url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("WAREHOUSE_DB_USER"),
    password=os.getenv("WAREHOUSE_DB_PASSWORD"),
    host=os.getenv("WAREHOUSE_DB_HOST"),
    port=int(os.getenv("WAREHOUSE_DB_PORT")),
    database=os.getenv("WAREHOUSE_DB_NAME"),
)

warehouse_engine = create_engine(connection_url)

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
    with warehouse_engine.connect() as connection:
        total_records = 0

        for table in tables:
            result = connection.execute(
                text(f"SELECT COUNT(*) FROM raw.{table}")
            )

            count = result.scalar()
            total_records += count

            print(f"{table}: {count} records")

        print(f"\nTotal records in warehouse: {total_records}")

finally:
    warehouse_engine.dispose()