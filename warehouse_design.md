# Warehouse Design

## Overview

The data warehouse will organise online retail data
to support business reporting and analysis.

## Planned Tables

### Dimension Tables
- dim_customers
- dim_products
- dim_addresses
- dim_date

### Fact Tables
- fct_orders
- fct_order_items
- fct_payments

## Design Note

The warehouse will use a star schema to make it easier
to analyse orders, products, customers and payments.

The final table relationships and columns will be
confirmed after inspecting the source database.