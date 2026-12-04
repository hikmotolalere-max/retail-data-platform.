
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Load the .env file from the main project folder
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path, override=True)

# Read source database settings
host = os.getenv("SOURCE_DB_HOST")
port = os.getenv("SOURCE_DB_PORT")
database = os.getenv("SOURCE_DB_NAME")
username = os.getenv("SOURCE_DB_USER")
password = os.getenv("SOURCE_DB_PASSWORD")

# Check for missing settings
required = {
    "SOURCE_DB_HOST": host,
    "SOURCE_DB_PORT": port,
    "SOURCE_DB_NAME": database,
    "SOURCE_DB_USER": username,
    "SOURCE_DB_PASSWORD": password,
}

missing = [key for key, value in required.items() if not value]

if missing:
    raise ValueError("Missing settings in .env: " + ", ".join(missing))

# Build the database connection safely
url = URL.create(
    "postgresql+psycopg2",
    username=username,
    password=password,
    host=host,
    port=int(port),
    database=database,
)

engine = create_engine(
    url,
    connect_args={"connect_timeout": 10, "sslmode": "require"}
)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("Database connection successful!")
        print(result.fetchone()[0])

except Exception as error:
    print("Connection failed.")
    print(error)
