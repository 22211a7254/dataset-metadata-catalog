import sqlite3
import os
from logger import database_logger, error_logger

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database path
DATABASE_PATH = os.path.join(
    BASE_DIR,
    "database",
    "dataset_catalog.db"
)

# Schema path
SCHEMA_PATH = os.path.join(
    BASE_DIR,
    "database",
    "schema.sql"
)


def create_database():
    """Create SQLite database and tables"""

    connection = None

    try:

        # Validate schema file
        if not os.path.exists(SCHEMA_PATH):
            error_logger.error("schema.sql file not found.")
            print("schema.sql file not found.")
            return

        # Connect database
        connection = sqlite3.connect(DATABASE_PATH)

        database_logger.info("Connected to SQLite database.")

        # Read schema
        with open(SCHEMA_PATH, "r") as file:
            sql_script = file.read()

        # Execute schema
        connection.executescript(sql_script)

        connection.commit()

        database_logger.info(
            "Database and datasets table created successfully."
        )

        print("Database created successfully!")
        print("Table 'datasets' created successfully!")

    except sqlite3.Error as e:

        error_logger.error(f"SQLite Error : {e}")
        print("SQLite Error:", e)

    except Exception as e:

        error_logger.error(f"Unexpected Error : {e}")
        print("Error:", e)

    finally:

        if connection:
            connection.close()
            database_logger.info("Database connection closed.")


if __name__ == "__main__":
    create_database()