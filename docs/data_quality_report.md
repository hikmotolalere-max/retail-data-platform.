# Data Quality Report

## 1. Introduction

This report documents the data quality checks performed on the Online Retail Data Platform source data before and after loading it into the warehouse.

The checks were carried out to assess data completeness, consistency, and the reliability of relationships between tables.

## 2. Source Data Overview

The source database contains seven tables:

| Table | Row Count |
|---|---:|
| addresses | 465 |
| categories | 8 |
| customers | 310 |
| order_items | 3,651 |
| orders | 1,500 |
| payments | 1,583 |
| products | 48 |
| **Total** | **7,565** |

All seven source tables were extracted and loaded into the warehouse raw schema.

## 3. Referential Integrity Checks

The source database did not have declared primary key, foreign key, or unique constraints.

To verify the logical relationships between tables, LEFT JOIN checks were performed to identify records without matching parent records.

The following relationships were checked:

| Child Table | Column | Parent Table | Result |
|---|---|---|---|
| orders | customer_id | customers | 0 unmatched |
| addresses | customer_id | customers | 0 unmatched |
| order_items | order_id | orders | 0 unmatched |
| order_items | product_id | products | 0 unmatched |
| products | category_id | categories | 0 unmatched |
| orders | shipping_address_id | addresses | 0 unmatched for non-null values |
| payments | order_id | orders | 0 unmatched |

**Result:** No unmatched records were found in the relationships checked.

## 4. dbt Data Quality Tests

dbt tests were used to check data quality in the staging models.

The tests included:

- `not_null`: Checks that important columns do not contain NULL values.
- `unique`: Checks that selected identifier columns contain no duplicate values.
- `relationships`: Checks that related records have matching values in the referenced tables.

### Test Results

| Test Category | Number of Tests |
|---|---:|
| not_null and unique | 14 |
| relationships | 6 |
| **Total** | **20** |

**Result:** All 20 dbt tests passed, with zero warnings and zero errors.

These results indicate that the tested columns met the configured data quality rules.

## 5. Warehouse Data Validation

After loading the source data into the warehouse, row counts were compared between the source tables and their corresponding raw warehouse tables.

**Result:** All seven tables had matching row counts, with a total of 7,565 records loaded.

### Limitations and Recommendations

- The source database did not have declared primary key or foreign key constraints.
- The dbt tests cover configured columns and relationships; they do not guarantee that every possible data issue has been detected.
- Future improvements should include checks for duplicate business records, invalid dates, negative quantities, and unexpected payment or order statuses.
- Incremental loading should be tested with newly inserted and updated source records.

## 6. Conclusion

The source-to-warehouse row-count checks, relationship checks, and dbt tests provided evidence that the extracted data was loaded consistently and met the configured quality rules.

Further validation is recommended before using the data for production business decisions.