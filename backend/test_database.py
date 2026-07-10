import sqlite3

DATABASE_PATH = r"C:\Users\laxmi\dataset-metadata-catalog\database\dataset_catalog.db"

connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()

cursor.execute("SELECT * FROM datasets")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()