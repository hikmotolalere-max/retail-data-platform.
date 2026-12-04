
import logging
import time
from pathlib import Path
from datetime import datetime, timezone

import pandas as pd
from sqlalchemy import text

from src.load.load_data import create_engine_from_env


# Database connections
source_engine = create_engine_from_env("SOURCE")
warehouse_engine = create_engine_from_env("WAREHOUSE")


# Tables and unique identifiers
TABLES = {
    "addresses": "address_id",
    "categories": "category_id",
    "customers": "customer_id",
    "order_items": "order_item_id",
    "orders": "order_id",
    "payments": "payment_id",
    "products": "product_id",
}

# Pipeline settings
CHUNK_SIZE = 1000
MAX_RETRIES = 3


# Configure logging
PROJECT_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "incremental_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def run_with_retries(operation, description):
    """Retry a failed operation up to three times."""

    for attempt in range(1, MAX_RETRIES + 2):
        try:
            return operation()

        except Exception as error:
            logging.exception(
                "%s failed on attempt %s",
                description,
                attempt
            )

            if attempt > MAX_RETRIES:
                raise

            wait_seconds = 2 ** (attempt - 1)

            print(
                f"{description} failed. "
                f"Retrying in {wait_seconds} seconds..."
            )

            time.sleep(wait_seconds)


def get_last_updated_at(table):
    query = text("""
        SELECT last_updated_at
        FROM raw.pipeline_state
        WHERE table_name = :table_name
    """)

    with warehouse_engine.connect() as connection:
        result = connection.execute(
            query,
            {"table_name": table}
        ).fetchone()

    return result[0] if result else None


def upsert_table(table, data, key):
    """Insert new records or update existing records."""

    if data.empty:
        return

    staging_table = f"staging_{table}"

    data.to_sql(
        staging_table,
        warehouse_engine,
        schema="raw",
        if_exists="replace",
        index=False
    )

    columns = list(data.columns)

    column_names = ", ".join(
        f'"{column}"' for column in columns
    )

    update_columns = [
        column for column in columns
        if column != key
    ]

    update_statement = ", ".join(
        f'"{column}" = EXCLUDED."{column}"'
        for column in update_columns
    )

    query = text(f"""
        INSERT INTO raw."{table}" ({column_names})
        SELECT {column_names}
        FROM raw."{staging_table}"
        ON CONFLICT ("{key}")
        DO UPDATE SET {update_statement}
    """)

    with warehouse_engine.begin() as connection:
        connection.execute(query)

        connection.execute(
            text(f'DROP TABLE raw."{staging_table}"')
        )


def update_pipeline_state(table, timestamp):
    query = text("""
        INSERT INTO raw.pipeline_state (
            table_name,
            last_updated_at
        )
        VALUES (:table_name, :last_updated_at)
        ON CONFLICT (table_name)
        DO UPDATE SET
            last_updated_at = EXCLUDED.last_updated_at
    """)

    with warehouse_engine.begin() as connection:
        connection.execute(
            query,
            {
                "table_name": table,
                "last_updated_at": timestamp
            }
        )


def record_pipeline_run(
    table,
    started_at,
    finished_at,
    status,
    rows_read,
    error_message=None
):
    query = text("""
        INSERT INTO raw.pipeline_runs (
            table_name,
            started_at,
            finished_at,
            status,
            rows_read,
            error_message
        )
        VALUES (
            :table_name,
            :started_at,
            :finished_at,
            :status,
            :rows_read,
            :error_message
        )
    """)

    with warehouse_engine.begin() as connection:
        connection.execute(
            query,
            {
                "table_name": table,
                "started_at": started_at,
                "finished_at": finished_at,
                "status": status,
                "rows_read": rows_read,
                "error_message": error_message
            }
        )


def extract_and_load_table(table, key):
    """Extract and load one table, using chunks for order_items."""

    last_updated_at = get_last_updated_at(table)

    if last_updated_at is None:
        query = text(f'SELECT * FROM shop."{table}"')
        params = {}
    else:
        query = text(f"""
            SELECT *
            FROM shop."{table}"
            WHERE updated_at > :last_updated_at
        """)

        params = {
            "last_updated_at": last_updated_at
        }

    rows_read = 0
    latest_timestamp = None

    if table == "order_items":

        chunks = pd.read_sql_query(
            query,
            source_engine,
            params=params,
            chunksize=CHUNK_SIZE
        )

        for chunk_number, chunk in enumerate(chunks, start=1):

            if not chunk.empty:
                upsert_table(table, chunk, key)

                rows_read += len(chunk)

                chunk_max = chunk["updated_at"].max()

                if (
                    latest_timestamp is None
                    or chunk_max > latest_timestamp
                ):
                    latest_timestamp = chunk_max

                print(
                    f"order_items: chunk {chunk_number}, "
                    f"{len(chunk)} rows loaded."
                )

    else:

        data = pd.read_sql_query(
            query,
            source_engine,
            params=params
        )

        if not data.empty:
            upsert_table(table, data, key)

            rows_read = len(data)
            latest_timestamp = data["updated_at"].max()

    # Advance the watermark only after the entire table succeeds.
    if latest_timestamp is not None:
        update_pipeline_state(table, latest_timestamp)

    return rows_read


def process_table(table, key):

    started_at = datetime.now(timezone.utc)
    rows_read = 0

    try:
        logging.info("Starting table: %s", table)

        rows_read = run_with_retries(
            lambda: extract_and_load_table(table, key),
            f"Loading {table}"
        )

        finished_at = datetime.now(timezone.utc)

        record_pipeline_run(
            table,
            started_at,
            finished_at,
            "success",
            rows_read
        )

        logging.info(
            "%s completed successfully. Rows read: %s",
            table,
            rows_read
        )

        print(f"{table}: {rows_read} rows processed.")

    except Exception as error:

        finished_at = datetime.now(timezone.utc)

        logging.exception("Table failed: %s", table)

        record_pipeline_run(
            table,
            started_at,
            finished_at,
            "failed",
            rows_read,
            str(error)
        )

        print(f"{table}: FAILED - {error}")


def main():

    try:
        for table, key in TABLES.items():
            process_table(table, key)

        print("\nIncremental pipeline execution finished.")

    finally:
        source_engine.dispose()
        warehouse_engine.dispose()


if __name__ == "__main__":
    main()
