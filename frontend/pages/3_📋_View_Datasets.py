import streamlit as st
import requests
import pandas as pd

from config import BASE_URL

API_URL = f"{BASE_URL}/datasets"

# --------------------------------
# Page Configuration
# --------------------------------
st.set_page_config(
    page_title="View Datasets",
    page_icon="📋",
    layout="wide"
)

st.title("📋 View Datasets")
st.caption("Browse, search and download available datasets.")

# --------------------------------
# Fetch Data
# --------------------------------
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

# --------------------------------
# Search
# --------------------------------
search = st.text_input(
    "🔍 Search Dataset",
    placeholder="Search by Dataset ID, Dataset Title, Publisher or Sector..."
)

filtered_df = df.copy()

if search:

    filtered_df = filtered_df[
        (
            filtered_df["Dataset ID"]
            .astype(str)
            .str.contains(search, case=False, na=False)
        )
        |
        (
            filtered_df["Dataset Title"]
            .astype(str)
            .str.contains(search, case=False, na=False)
        )
        |
        (
            filtered_df["Publisher"]
            .astype(str)
            .str.contains(search, case=False, na=False)
        )
        |
        (
            filtered_df["Sector"]
            .astype(str)
            .str.contains(search, case=False, na=False)
        )
    ]

st.success(f"Showing {len(filtered_df)} dataset(s)")

st.divider()

# --------------------------------
# Select Dataset
# --------------------------------
st.subheader("📄 View Dataset Details")

dataset_ids = filtered_df["Dataset ID"].tolist()

selected_dataset = st.selectbox(
    "Select Dataset ID",
    dataset_ids
)

if selected_dataset:

    try:
        requests.put(
            f"{BASE_URL}/datasets/{selected_dataset}/view"
        )
    except:
        pass

    dataset = filtered_df[
        filtered_df["Dataset ID"] == selected_dataset
    ].iloc[0]

    details_df = pd.DataFrame(
        {
            "Field": dataset.index,
            "Value": dataset.values
        }
    )

    st.dataframe(
        details_df,
        use_container_width=True,
        hide_index=True
    )

st.divider()

# --------------------------------
# All Dataset Records
# --------------------------------
st.subheader("📋 All Dataset Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# --------------------------------
# Download CSV
# --------------------------------
csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

if st.download_button(
    label="📥 Download CSV",
    data=csv,
    file_name="datasets.csv",
    mime="text/csv"
):

    try:
        requests.put(
            f"{BASE_URL}/datasets/{selected_dataset}/download"
        )
    except:
        pass

    st.success("Dataset downloaded successfully.")