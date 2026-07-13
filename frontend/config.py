# Flask Backend URL

import os

# Flask Backend URL
BASE_URL = os.getenv(
    "BASE_URL",
    "http://127.0.0.1:5000"
)

APP_TITLE = "Dataset Metadata Catalog"
LAYOUT = "wide"
PAGE_ICON = "📊"
REQUEST_TIMEOUT = 10