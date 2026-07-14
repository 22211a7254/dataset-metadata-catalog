CREATE TABLE IF NOT EXISTS datasets (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    "Dataset ID" TEXT UNIQUE NOT NULL,
    "Dataset Title" TEXT NOT NULL,
    "Description" TEXT,
    "Publisher" TEXT,
    "Source Platform" TEXT,
    "Sector" TEXT,
    "Geographical Coverage" TEXT,
    "Access Level" TEXT,
    "Time Granularity" TEXT,
    "Update Frequency" TEXT,
    "Year Range" TEXT,
    "Last Updated" TEXT,
    "Indicators" TEXT,
    "Units" TEXT,
    "Keywords" TEXT,
    "File Type" TEXT,
    "Rows" INTEGER,
    "Columns" INTEGER,
    "Dataset URL" TEXT,

    "View Count" INTEGER DEFAULT 0,
    "Download Count" INTEGER DEFAULT 0

);