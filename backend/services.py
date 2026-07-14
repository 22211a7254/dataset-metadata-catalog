from db import get_db_connection
from logger import api_logger, database_logger, error_logger
from datetime import datetime

# ==========================
# GET ALL DATASETS
# ==========================
def get_all_datasets():

    connection = None

    try:
        api_logger.info("GET /datasets called")

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM datasets")

        rows = cursor.fetchall()

        database_logger.info("Fetched all datasets successfully.")

        return [dict(row) for row in rows]

    except Exception as e:
        error_logger.error(f"Error fetching datasets: {e}")
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()


# ==========================
# GET DATASET BY ID
# ==========================
def get_dataset_by_id(dataset_id):

    connection = None

    try:
        api_logger.info(f"GET dataset by ID : {dataset_id}")

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            'SELECT * FROM datasets WHERE "Dataset ID"=?',
            (dataset_id,)
        )

        row = cursor.fetchone()

        if row:
            database_logger.info(f"Dataset {dataset_id} fetched.")
            return dict(row)

        return None

    except Exception as e:
        error_logger.error(f"Error fetching dataset: {e}")
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()


# ==========================
# ADD DATASET
# ==========================
def add_dataset(data):

    connection = None

    try:
        api_logger.info("POST /datasets called")
        print("Before:", data.get("Last Updated"))

        # Automatically update Last Updated
        data["Last Updated"] = datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        )
        print("After:", data["Last Updated"])

        connection = get_db_connection()
        cursor = connection.cursor()

        columns = ','.join([f'"{col}"' for col in data.keys()])
        placeholders = ','.join(['?'] * len(data))

        query = f'''
        INSERT INTO datasets ({columns})
        VALUES ({placeholders})
        '''

        cursor.execute(query, tuple(data.values()))

        connection.commit()

        database_logger.info("New dataset inserted successfully.")

        return {"message": "Dataset added successfully"}

    except Exception as e:
        error_logger.error(f"Insert Error : {e}")
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()
            
# ==========================
# UPDATE DATASET
# ==========================
def update_dataset(dataset_id, data):

    connection = None

    try:
        api_logger.info(f"PUT dataset : {dataset_id}")

        # Automatically update Last Updated
        data["Last Updated"] = datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        )

        connection = get_db_connection()
        cursor = connection.cursor()

        updates = ",".join(
            [f'"{key}"=?' for key in data.keys()]
        )

        values = list(data.values())
        values.append(dataset_id)

        query = f'''
        UPDATE datasets
        SET {updates}
        WHERE "Dataset ID"=?
        '''

        cursor.execute(query, values)

        connection.commit()

        database_logger.info(f"Dataset {dataset_id} updated.")

        return {"message": "Dataset updated successfully"}

    except Exception as e:
        error_logger.error(f"Update Error : {e}")
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()



# ==========================
# DELETE DATASET
# ==========================
def delete_dataset(dataset_id):

    connection = None

    try:
        api_logger.info(f"DELETE dataset : {dataset_id}")

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            'DELETE FROM datasets WHERE "Dataset ID"=?',
            (dataset_id,)
        )

        connection.commit()

        database_logger.info(f"Dataset {dataset_id} deleted.")

        return {"message": "Dataset deleted successfully"}

    except Exception as e:
        error_logger.error(f"Delete Error : {e}")
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()


# ==========================
# SEARCH DATASET
# ==========================
def search_dataset(keyword):

    connection = None

    try:
        api_logger.info(f"Searching datasets : {keyword}")

        connection = get_db_connection()
        cursor = connection.cursor()

        query = '''
        SELECT * FROM datasets
        WHERE
"Dataset ID" LIKE ?
OR "Dataset Title" LIKE ?
OR Publisher LIKE ?
OR Sector LIKE ?
OR Keywords LIKE ?
        '''

        search = f"%{keyword}%"

        cursor.execute(
    query,
    (
        search,
        search,
        search,
        search,
        search
    )
)

        rows = cursor.fetchall()

        database_logger.info(
            f"Search completed for keyword : {keyword}"
        )

        return [dict(row) for row in rows]

    except Exception as e:
        error_logger.error(f"Search Error : {e}")
        return {"error": str(e)}

    finally:
        if connection:
            connection.close()
            
# ==========================
# INCREMENT VIEW COUNT
# ==========================
def increment_view_count(dataset_id):

    connection = None

    try:

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            '''
            UPDATE datasets
            SET "View Count" = "View Count" + 1
            WHERE "Dataset ID" = ?
            ''',
            (dataset_id,)
        )

        connection.commit()

        database_logger.info(
            f"View count updated for {dataset_id}"
        )

        return {"message": "View count updated successfully"}

    except Exception as e:

        error_logger.error(f"View Count Error : {e}")

        return {"error": str(e)}

    finally:

        if connection:
            connection.close()


# ==========================
# INCREMENT DOWNLOAD COUNT
# ==========================
def increment_download_count(dataset_id):

    connection = None

    try:

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            '''
            UPDATE datasets
            SET "Download Count" = "Download Count" + 1
            WHERE "Dataset ID" = ?
            ''',
            (dataset_id,)
        )

        connection.commit()

        database_logger.info(
            f"Download count updated for {dataset_id}"
        )

        return {"message": "Download count updated successfully"}

    except Exception as e:

        error_logger.error(f"Download Count Error : {e}")

        return {"error": str(e)}

    finally:

        if connection:
            connection.close()