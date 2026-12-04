
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

project_root = Path(__file__).resolve().parents[2]
load_dotenv(project_root / ".env")


def create_database_engine(prefix):
    connection_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv(f"{prefix}_DB_USER"),
        password=os.getenv(f"{prefix}_DB_PASSWORD"),
        host=os.getenv(f"{prefix}_DB_HOST"),
        port=int(os.getenv(f"{prefix}_DB_PORT")),
        database=os.getenv(f"{prefix}_DB_NAME"),
    )
    return create_engine(connection_url)


source_engine = create_database_engine("SOURCE")

try:
    query = "SELECT * FROM shop.categories"

    categories = pd.read_sql(query, source_engine)

    print("Categories extracted successfully!")
    print(f"Total records: {len(categories)}")
    print(categories.head())

except Exception as error:
    print("Category extraction failed.")
    print(error)

finally:
    source_engine.dispose()
