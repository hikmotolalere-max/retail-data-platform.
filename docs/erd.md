# Online Retail Data Platform – Entity Relationship Diagram

## 1. ERD

The Entity Relationship Diagram (ERD) illustrates the seven tables in the online retail database and their logical relationships.

```mermaid
erDiagram
    CUSTOMERS ||--o{ ADDRESSES : has
    CUSTOMERS ||--o{ ORDERS : places
    ADDRESSES ||--o{ ORDERS : ships_to
    CATEGORIES ||--o{ PRODUCTS : contains
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : included_in
    ORDERS ||--o{ PAYMENTS : has

    CUSTOMERS {
        int customer_id
    }

    ADDRESSES {
        int address_id
        int customer_id
    }

    CATEGORIES {
        int category_id
    }

    PRODUCTS {
        int product_id
        int category_id
    }

    ORDERS {
        int order_id
        int customer_id
        int shipping_address_id
    }

    ORDER_ITEMS {
        int order_id
        int product_id
    }

    PAYMENTS {
        int order_id
    }
```

## 2. Relationship Description

| Relationship | Description |
|---|---|
| Customers – Addresses | A customer can have multiple addresses. |
| Customers – Orders | A customer can place multiple orders. |
| Addresses – Orders | An address can be associated with multiple orders. |
| Categories – Products | A category can contain multiple products. |
| Orders – Order Items | An order can contain multiple order items. |
| Products – Order Items | A product can appear in multiple order items. |
| Orders – Payments | An order can have multiple payment records. |

## 3. Referential Integrity

The relationships shown in this diagram were inferred from the source table columns and verified using SQL LEFT JOIN checks.

The source database did not have declared primary key or foreign key constraints for these relationships.

All seven relationship checks returned zero unmatched records. For the shipping address relationship, only non-null shipping address values were checked.

## 4. Conclusion

The ERD provides a logical view of the online retail database structure. It helps explain how customers, products, orders, addresses, and payments are connected and supports the design of the warehouse dimension and fact models.