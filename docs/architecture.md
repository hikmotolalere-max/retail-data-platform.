# Online Retail Data Platform Architecture

## 1. Project Overview

The Online Retail Data Platform is designed to extract data from a source PostgreSQL database, load it into a separate warehouse database, transform it using dbt, and prepare it for business analysis.

The platform uses Python, pandas, SQLAlchemy, PostgreSQL, and dbt.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A["Source Database<br/>Supabase PostgreSQL<br/>shop schema"]
    B["Python Extraction<br/>pandas"]
    C["Python Loading<br/>SQLAlchemy"]
    D["Warehouse Database<br/>Supabase PostgreSQL<br/>raw schema"]
    E["dbt Staging Models<br/>stg_*"]
    F["dbt Mart Models<br/>Dimensions and Facts"]
    G["Analytics Layer<br/>SQL Business Analysis"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Supabase PostgreSQL | Source and warehouse databases |
| Python | Data extraction and loading |
| pandas | Data handling and processing |
| SQLAlchemy | Database connectivity and loading |
| dbt | Data transformation and testing |
| SQL | Data analysis and validation |
| Git and GitHub | Version control and project storage |
| Visual Studio Code | Development environment |

## 4. Data Flow Description

### Step 1: Source Database

The source data is stored in a Supabase PostgreSQL database under the `shop` schema.

It contains seven tables:

- customers
- addresses
- categories
- products
- orders
- order_items
- payments

### Step 2: Data Extraction

Python is used to connect to the source database and extract records from the seven source tables.

The pandas library is used to handle the extracted data.

### Step 3: Data Loading

SQLAlchemy provides database connectivity, while pandas is used to load the extracted records into the warehouse.

### Step 4: Data Warehouse

A separate Supabase PostgreSQL database serves as the destination warehouse.

The extracted tables are stored in the `raw` schema.

### Step 5: dbt Staging

dbt reads the raw warehouse tables and creates staging models using the `stg_*` naming convention.

These models provide a structured foundation for further transformations.

### Step 6: dbt Mart Models

The transformed data is organised into dimension and fact models in the `analytics` schema.

The models include:

- `dim_customers`
- `dim_products`
- `dim_addresses`
- `fact_orders`
- `fact_order_items`
- `fact_payments`

An incremental orders model is also included.

### Step 7: Analytics Layer

SQL queries are used to analyse the transformed data and generate business insights.

The analyses cover:

- Monthly revenue performance
- Top products by category
- Customer lifetime value
- Payment success rates
- New and returning customers

## 5. Current Implementation Status

The following components have been implemented and tested:

- Source database connection
- Python data extraction
- Full data loading into the warehouse
- Warehouse row-count validation
- dbt staging models
- dbt dimension and fact models
- dbt data quality tests
- dbt incremental model
- SQL business analysis queries
- dbt documentation and lineage generation

## 6. Current Limitations

The current Python loading process uses a full-load approach.

The following improvements are still required or need further validation:

- Complete incremental loading and upsert handling in the Python pipeline
- Testing incremental processing with genuinely new and updated source records
- Automated scheduling and orchestration
- Enhanced logging and retry handling
- Additional data quality checks

## 7. Conclusion

The architecture provides a foundation for an online retail data platform. It demonstrates how data can move from a PostgreSQL source database into a separate warehouse, be transformed using dbt, and become available for business analysis.

Future improvements can make the platform more automated, reliable, and suitable for larger datasets.