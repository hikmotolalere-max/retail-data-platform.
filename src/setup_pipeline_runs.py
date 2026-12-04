from sqlalchemy import text
from src.load.load_data import create_engine_from_env


def main():
    warehouse_engine = create_engine_from_env("WAREHOUSE")

    create_table_query = text("""
        CREATE TABLE IF NOT EXISTS raw.pipeline_runs (
            run_id BIGSERIAL PRIMARY KEY,
            table_name VARCHAR(100) NOT NULL,
            started_at TIMESTAMPTZ NOT NULL,
            finished_at TIMESTAMPTZ,
            status VARCHAR(20) NOT NULL,
            rows_read BIGINT DEFAULT 0,
            error_message TEXT
        );
    """)

    try:
        with warehouse_engine.begin() as connection:
            connection.execute(create_table_query)

        print("Pipeline runs table created successfully.")

    except Exception as error:
        print("Failed to create pipeline runs table.")
        print(error)

    finally:
        warehouse_engine.dispose()


if __name__ == "__main__":
    main()