import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Source database settings
SOURCE_DB_HOST = os.getenv("SOURCE_DB_HOST")
SOURCE_DB_PORT = os.getenv("SOURCE_DB_PORT")
SOURCE_DB_NAME = os.getenv("SOURCE_DB_NAME")
SOURCE_DB_USER = os.getenv("SOURCE_DB_USER")
SOURCE_DB_PASSWORD = os.getenv("SOURCE_DB_PASSWORD")

# Warehouse database settings
WAREHOUSE_DB_HOST = os.getenv("WAREHOUSE_DB_HOST")
WAREHOUSE_DB_PORT = os.getenv("WAREHOUSE_DB_PORT")
WAREHOUSE_DB_NAME = os.getenv("WAREHOUSE_DB_NAME")
WAREHOUSE_DB_USER = os.getenv("WAREHOUSE_DB_USER")
WAREHOUSE_DB_PASSWORD = os.getenv("WAREHOUSE_DB_PASSWORD")