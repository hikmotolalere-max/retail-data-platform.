# Online Retail Data Platform

## About the Project

The Online Retail Data Platform is a Data Engineering capstone project that demonstrates how data can be extracted from a PostgreSQL source database, loaded into a separate data warehouse, transformed using dbt, and prepared for business analysis.

The project uses an online retail dataset containing customer, product, order, address, and payment information.

## Project Objectives

- Extract data from a PostgreSQL source database.
- Load data into a separate PostgreSQL data warehouse.
- Implement full and incremental data loading with Python.
- Support safe reruns through idempotent upserts.
- Track pipeline executions and processing results.
- Transform raw data into staging models and analytical fact and dimension tables using dbt.
- Apply data quality tests.
- Use SQL to answer business questions about the retail business.

## Architecture

The platform follows this workflow:

1. **Source:** Online retail data stored in PostgreSQL under the `shop` schema.
2. **Extraction:** Python and pandas extract records from the source.
3. **Loading:** SQLAlchemy loads data into the warehouse's `raw` schema.
4. **Transformation:** dbt creates staging models and analytical models.
5. **Analysis:** SQL queries answer business questions using the transformed data.

See `docs/architecture.md` for the architecture diagram and further details.

## Tools and Technologies

- Python
- pandas
- SQLAlchemy
- PostgreSQL
- dbt Core
- dbt-postgres
- SQL
- Git and GitHub

## Data Sources

The source database contains seven tables:

- Customers
- Addresses
- Categories
- Products
- Orders
- Order Items
- Payments

The inspected source dataset contains 7,565 records across these tables.

## Data Pipeline Features

- Full data loading.
- Incremental loading using `updated_at` watermarks.
- Idempotent upserts using unique identifiers.
- Pipeline execution tracking in `raw.pipeline_runs`.
- Watermark tracking in `raw.pipeline_state`.
- Chunked processing of the `order_items` table.
- Logging and retry handling for failed operations.

## dbt Transformations

The dbt project contains:

- Seven staging models.
- Six analytical fact and dimension models.
- An incremental orders model.
- A CSV seed reference file.
- Data quality tests.
- Generated documentation and model lineage.

The staging models prepare source data for analysis, while the analytical models organise it into fact and dimension structures.

## SQL Business Analysis

Five SQL analyses were developed:

1. Monthly revenue compared with the previous month.
2. Top five products by revenue within each category.
3. Customer lifetime value and customer segmentation.
4. Payment success rate by payment method.
5. New versus returning customers by month.

Query files are available in the `sql/` directory. Their interpretations are documented in `docs/sql_analysis_interpretations.md`.

## Data Quality

Data quality checks include:

- Null and uniqueness checks.
- Relationship checks between related tables.
- Source-to-warehouse record count verification.
- dbt tests.

The implemented dbt test suite passed 20 tests during validation.

See `docs/data_quality_report.md` for the detailed results and limitations.

## Project Documentation

Additional project documentation is available in the `docs/` directory:

- Architecture documentation.
- Entity Relationship Diagram (ERD).
- Data quality report.
- SQL analysis interpretations.
- dbt lineage screenshot.

## Running the Project

### 1. Configure the environment

Create a local `.env` file using `.env.example` as a guide.

Add the required source and warehouse database connection details. Never commit database credentials or secrets.

### 2. Install Python dependencies

```bash
pip install pandas sqlalchemy psycopg2-binary python-dotenv
```

Install the dbt PostgreSQL adapter:

```bash
pip install dbt-postgres
```

### 3. Run the Python pipeline

From the project root:

```bash
python -m src.load.incremental_load
```

### 4. Run dbt

Move into the dbt project directory:

```bash
cd dbt/retail_dbt
```

Run:

```bash
dbt debug
dbt run
dbt test
```

## Project Status

The main data pipeline, dbt transformations, data quality tests, and five SQL analyses have been implemented and tested. Final demonstration recording and submission preparation are the remaining activities.

## Author

Data Engineering Capstone Project — Cohort 1, Group 115.
