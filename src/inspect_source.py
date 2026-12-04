
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Load database settings
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Connect to the source database
url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("SOURCE_DB_USER"),
    password=os.getenv("SOURCE_DB_PASSWORD"),
    host=os.getenv("SOURCE_DB_HOST"),
    port=int(os.getenv("SOURCE_DB_PORT")),
    database=os.getenv("SOURCE_DB_NAME"),
)

engine = create_engine(
    url,
    connect_args={"sslmode": "require"}
)

with engine.connect() as connection:

    # List available tables
    query = text("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'shop'
        AND table_type = 'BASE TABLE'
        ORDER BY table_name;
    """)

    result = connection.execute(query)

    print("Tables in the shop schema:\n")

    for row in result:
        print(row[0])

    # Inspect table columns
    column_query = text("""
        SELECT
            table_name,
            column_name,
            data_type,
            is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'shop'
        ORDER BY table_name, ordinal_position;
    """)

    column_result = connection.execute(column_query)

    print("\nColumns in each table:\n")

    for row in column_result:
        print(
            f"Table: {row.table_name} | "
            f"Column: {row.column_name} | "
            f"Type: {row.data_type} | "
            f"Nullable: {row.is_nullable}"
        )

    # Inspect relationships and key constraints
    relationship_query = text("""
        SELECT
            tc.constraint_type,
            tc.table_name,
            kcu.column_name,
            ccu.table_name AS referenced_table,
            ccu.column_name AS referenced_column
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_name = kcu.constraint_name
            AND tc.table_schema = kcu.table_schema
        JOIN information_schema.constraint_column_usage ccu
            ON ccu.constraint_name = tc.constraint_name
            AND ccu.table_schema = tc.table_schema
        WHERE tc.constraint_type IN ('PRIMARY KEY', 'FOREIGN KEY', 'UNIQUE')
        AND tc.table_schema = 'shop'
        ORDER BY tc.table_name;
    """)

    relationship_result = connection.execute(relationship_query)

    print("\nTable relationships and constraints:\n")

    for row in relationship_result:
        print(
            f"{row.constraint_type}: "
            f"{row.table_name}.{row.column_name} -> "
            f"{row.referenced_table}.{row.referenced_column}"
        )
    # Check the number of records in each table
    print("\nRecord counts:\n")

    tables = [
        "addresses",
        "categories",
        "customers",
        "order_items",
        "orders",
        "payments",
        "products"
    ]

    for table in tables:
        count_query = text(f'SELECT COUNT(*) FROM shop."{table}"')
        count = connection.execute(count_query).scalar()

        print(f"{table}: {count} records")
    # Check orders linked to existing customers
    customer_check = text("""
        SELECT COUNT(*)
        FROM shop.orders o
        LEFT JOIN shop.customers c
            ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL;
    """)

    missing_customers = connection.execute(customer_check).scalar()

    print("\nCustomer relationship check:")
    print(f"Orders without a matching customer: {missing_customers}")
    # Check addresses linked to existing customers
    address_check = text("""
        SELECT COUNT(*)
        FROM shop.addresses a
        LEFT JOIN shop.customers c
            ON a.customer_id = c.customer_id
        WHERE c.customer_id IS NULL;
    """)

    missing_address_customers = connection.execute(address_check).scalar()

    print("\nAddress relationship check:")
    print(f"Addresses without a matching customer: {missing_address_customers}")
    # Check order items linked to existing orders
    order_item_check = text("""
        SELECT COUNT(*)
        FROM shop.order_items oi
        LEFT JOIN shop.orders o
            ON oi.order_id = o.order_id
        WHERE o.order_id IS NULL;
    """)

    missing_order_items = connection.execute(order_item_check).scalar()

    print("\nOrder item relationship check:")
    print(f"Order items without a matching order: {missing_order_items}")
    # Check order items linked to existing products
    product_check = text("""
        SELECT COUNT(*)
        FROM shop.order_items oi
        LEFT JOIN shop.products p
            ON oi.product_id = p.product_id
        WHERE p.product_id IS NULL;
    """)

    missing_products = connection.execute(product_check).scalar()

    print("\nProduct relationship check:")
    print(f"Order items without a matching product: {missing_products}")
    # Check products linked to existing categories
    category_check = text("""
        SELECT COUNT(*)
        FROM shop.products p
        LEFT JOIN shop.categories c
            ON p.category_id = c.category_id
        WHERE c.category_id IS NULL;
    """)

    missing_categories = connection.execute(category_check).scalar()

    print("\nCategory relationship check:")
    print(f"Products without a matching category: {missing_categories}")
    # Check orders linked to existing shipping addresses
    shipping_address_check = text("""
        SELECT COUNT(*)
        FROM shop.orders o
        LEFT JOIN shop.addresses a
            ON o.shipping_address_id = a.address_id
        WHERE o.shipping_address_id IS NOT NULL
          AND a.address_id IS NULL;
    """)

    missing_shipping_addresses = connection.execute(shipping_address_check).scalar()

    print("\nShipping address relationship check:")
    print(f"Orders with a missing shipping address record: {missing_shipping_addresses}")
    # Check payments linked to existing orders
    payment_check = text("""
        SELECT COUNT(*)
        FROM shop.payments p
        LEFT JOIN shop.orders o
            ON p.order_id = o.order_id
        WHERE o.order_id IS NULL;
    """)

    missing_payment_orders = connection.execute(payment_check).scalar()

    print("\nPayment relationship check:")
    print(f"Payments without a matching order: {missing_payment_orders}")