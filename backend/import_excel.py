import sqlite3
import pandas as pd
import os

from logger import database_logger, error_logger

# Excel file path
EXCEL_PATH = r"C:\Users\laxmi\OneDrive\Desktop\dataset_metadata_catalog.xlsx"

# Database path
DATABASE_PATH = r"C:\Users\laxmi\dataset-metadata-catalog\database\dataset_catalog.db"


def import_excel():

    connection = None

    try:

        # Check Excel file exists
        if not os.path.exists(EXCEL_PATH):
            error_logger.error("Excel file not found.")
            print("Excel file not found.")
            return

        # Read Excel
        df = pd.read_excel(EXCEL_PATH)

        # Remove extra spaces from column names
        df.columns = df.columns.str.strip()

        # Validate empty Excel
        if df.empty:
            error_logger.error("Excel file is empty.")
            print("Excel file is empty.")
            return

        # Validate Dataset ID
        if df["Dataset ID"].isnull().any():
            error_logger.error("Dataset ID contains empty values.")
            print("Dataset ID contains empty values.")
            return

        # Validate duplicate Dataset ID
        if df["Dataset ID"].duplicated().any():
            error_logger.error("Duplicate Dataset IDs found.")
            print("Duplicate Dataset IDs found.")
            return

        # Connect Database
        connection = sqlite3.connect(DATABASE_PATH)

        database_logger.info("Connected to database.")

        # Import Excel
        df.to_sql(
            "datasets",
            connection,
            if_exists="append",
            index=False
        )

        connection.commit()

        database_logger.info(
            f"{len(df)} records imported successfully."
        )

        print("====================================")
        print("Excel imported successfully!")
        print(f"Total records imported: {len(df)}")
        print("====================================")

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
    import_excel()