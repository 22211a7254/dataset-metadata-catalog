import streamlit as st
import requests
import pandas as pd
from config import BASE_URL, LAYOUT

API_URL = f"{BASE_URL}/datasets"

# Page Configuration

st.set_page_config(
    page_title="View Datasets",
    page_icon="📋",
    layout="wide"
)

st.title("📋 View Datasets")
st.caption("Browse and search all available datasets.")



# Fetch Data

try:
    response = requests.get(API_URL)

    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data)
    else:
        st.error("Failed to fetch datasets.")
        st.stop()

except Exception:
    st.error("Backend server is not running.")
    st.stop()

if df.empty:
    st.warning("No datasets available.")
    st.stop()

# Search

search = st.text_input(
    "🔍 Search Datasets",
    placeholder="Search by Dataset ID, Title, Publisher or Sector..."
)

if search:

    mask = df.astype(str).apply(
        lambda row: row.str.contains(
            search,
            case=False
        ).any(),
        axis=1
    )

    filtered_df = df[mask]

    if filtered_df.empty:
        st.warning("No matching datasets found.")
    else:
        st.success(f"Showing {len(filtered_df)} matching dataset(s).")

else:
    filtered_df = df


# Record Count

st.write(f"### 📦 Total Records: {len(filtered_df)}")

# Display Important Columns

important_columns = [
    "Dataset ID",
    "Dataset Title",
    "Publisher",
    "Sector",
    "Access Level",
    "Last Updated"
]

available_columns = [
    column for column in important_columns
    if column in filtered_df.columns
]

st.dataframe(
    filtered_df[available_columns],
    use_container_width=True,
    hide_index=True
)

# Download CSV

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Export Dataset (CSV)",
    data=csv,
    file_name="datasets.csv",
    mime="text/csv"
)