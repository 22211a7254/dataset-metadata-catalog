import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

from config import BASE_URL, LAYOUT

# --------------------------------
# Page Configuration
# --------------------------------
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout=LAYOUT
)

st.title("📊 Dashboard")
st.caption("Overview of the Dataset Metadata Catalog")
st.caption(
    f"🕒 Last Refreshed: {datetime.now().strftime('%d-%m-%Y %I:%M:%S %p')}"
)
if st.button("🔄 Refresh Dashboard"):
    st.rerun()

API_URL = f"{BASE_URL}/datasets"

# --------------------------------
# Fetch Data
# --------------------------------
try:

    response = requests.get(API_URL)

    if response.status_code == 200:

        datasets = response.json()

        if len(datasets) == 0:
            st.warning("No datasets found.")
            st.stop()

        df = pd.DataFrame(datasets)

    else:
        st.error("Unable to fetch datasets.")
        st.stop()

except Exception:
    st.error("Backend server is not running.")
    st.stop()

# --------------------------------
# Dashboard Metrics
# --------------------------------
total_datasets = len(df)

total_publishers = (
    df["Publisher"].nunique()
    if "Publisher" in df.columns
    else 0
)

total_sectors = (
    df["Sector"].nunique()
    if "Sector" in df.columns
    else 0
)

public_datasets = (
    len(df[df["Access Level"] == "Public"])
    if "Access Level" in df.columns
    else 0
)

st.subheader("📌 Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("📦 Total Datasets", total_datasets)
col2.metric("🏢 Publishers", total_publishers)
col3.metric("📂 Sectors", total_sectors)
col4.metric("🌍 Public Datasets", public_datasets)

st.divider()

# --------------------------------
# Sector Distribution
# --------------------------------
st.subheader("📈 Datasets by Sector")

if "Sector" in df.columns:

    sector_count = df["Sector"].value_counts()

    colors = [
        "#4CAF50",
        "#2196F3",
        "#FF9800",
        "#9C27B0",
        "#F44336",
        "#009688",
        "#795548",
        "#3F51B5",
        "#E91E63",
        "#607D8B"
    ]

    fig, ax = plt.subplots(figsize=(11, 4))

    ax.bar(
        sector_count.index,
        sector_count.values,
        color=colors[:len(sector_count)]
    )

    ax.set_title("Sector Distribution")
    ax.set_xlabel("Sector")
    ax.set_ylabel("Datasets")

    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    st.pyplot(fig)

st.divider()

# --------------------------------
# Publisher Distribution
# --------------------------------
st.subheader("🏢 Datasets by Publisher")

if "Publisher" in df.columns:

    publisher_count = df["Publisher"].value_counts()

    colors = [
        "#673AB7",
        "#03A9F4",
        "#8BC34A",
        "#FFC107",
        "#FF5722",
        "#9E9E9E",
        "#E91E63",
        "#00BCD4",
        "#3F51B5",
        "#795548"
    ]

    fig, ax = plt.subplots(figsize=(11, 4))

    ax.bar(
        publisher_count.index,
        publisher_count.values,
        color=colors[:len(publisher_count)]
    )

    ax.set_title("Publisher Distribution")
    ax.set_xlabel("Publisher")
    ax.set_ylabel("Datasets")

    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    st.pyplot(fig)

st.divider()

# --------------------------------
# Search Dataset
# --------------------------------
st.subheader("🔍 Search Dataset")

search = st.text_input(
    "Search by Dataset Title, Publisher or Sector"
)

display_df = df.copy()

if search:

    display_df = display_df[
        display_df.astype(str)
        .apply(
            lambda x: x.str.contains(
                search,
                case=False
            )
        )
        .any(axis=1)
    ]

st.divider()

# --------------------------------
# Dataset Table
# --------------------------------
st.subheader("📋 Available Datasets")

columns = [
    "Dataset ID",
    "Dataset Title",
    "Publisher",
    "Sector",
    "Access Level",
    "Last Updated"
]

available_columns = [
    column for column in columns
    if column in display_df.columns
]

st.dataframe(
    display_df[available_columns],
    use_container_width=True,
    hide_index=True
)