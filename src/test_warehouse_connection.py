
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

project_root = Path(__file__).resolve().parents[1]
load_dotenv(project_root / ".env")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("WAREHOUSE_DB_USER"),
    password=os.getenv("WAREHOUSE_DB_PASSWORD"),
    host=os.getenv("WAREHOUSE_DB_HOST"),
    port=int(os.getenv("WAREHOUSE_DB_PORT")),
    database=os.getenv("WAREHOUSE_DB_NAME"),
)

engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print("Warehouse connection successful!")
        print(result.scalar())
except Exception as error:
    print("Warehouse connection failed.")
    print(error)
finally:
    engine.dispose()