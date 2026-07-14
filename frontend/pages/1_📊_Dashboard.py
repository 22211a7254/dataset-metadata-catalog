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
# Search
# --------------------------------

st.subheader("🔍 Search Dataset")

search = st.text_input(
    "",
    placeholder="Search by Dataset ID, Dataset Title, Publisher or Sector..."
)

display_df = df.copy()

if search:

    display_df = display_df[
        (
            display_df["Dataset ID"].astype(str).str.contains(search, case=False, na=False)
        )
        |
        (
            display_df["Dataset Title"].astype(str).str.contains(search, case=False, na=False)
        )
        |
        (
            display_df["Publisher"].astype(str).str.contains(search, case=False, na=False)
        )
        |
        (
            display_df["Sector"].astype(str).str.contains(search, case=False, na=False)
        )
    ]

st.divider()

# --------------------------------
# Summary Cards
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

total_views = (
    df["View Count"].sum()
    if "View Count" in df.columns
    else 0
)

total_downloads = (
    df["Download Count"].sum()
    if "Download Count" in df.columns
    else 0
)

# --------------------------------
# Latest Updated Date & Time
# --------------------------------
# --------------------------------
# Latest Updated Date & Time
# --------------------------------

latest_updated = "-"

if "Last Updated" in df.columns:

    try:

        parsed_dates = []

        for value in df["Last Updated"]:

            if pd.isna(value):
                continue

            value = str(value).strip()

            date = None

            # Format: 14-07-2026 01:25:40 PM
            try:
                date = datetime.strptime(
                    value,
                    "%d-%m-%Y %I:%M:%S %p"
                )
            except:
                pass

            # Format: 14-07-2026
            if date is None:
                try:
                    date = datetime.strptime(
                        value,
                        "%d-%m-%Y"
                    )
                except:
                    pass

            # Format: 2026-07-07 00:00:00
            if date is None:
                try:
                    date = datetime.strptime(
                        value,
                        "%Y-%m-%d %H:%M:%S"
                    )
                except:
                    pass

            # Format: 2025-07-13
            if date is None:
                try:
                    date = datetime.strptime(
                        value,
                        "%Y-%m-%d"
                    )
                except:
                    pass

            if date is not None:
                parsed_dates.append(date)

        if parsed_dates:
            latest_updated = max(parsed_dates).strftime(
                "%d-%m-%Y %I:%M:%S %p"
            )

    except Exception as e:
        st.write(e)

st.subheader("📌 Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("📦 Total Datasets", total_datasets)
col2.metric("🏢 Publishers", total_publishers)
col3.metric("📂 Sectors", total_sectors)
col4.metric("🌍 Public Datasets", public_datasets)

col5, col6, col7, col8 = st.columns(4)

col5.metric("👀 Total Views", total_views)
col6.metric("📥 Downloads", total_downloads)
col7.metric(
    "📅 Last Updated",
    latest_updated
)
col8.metric("🔍 Search Results", len(display_df))

st.divider()

# --------------------------------
# Sector Distribution
# --------------------------------

st.subheader("📈 Datasets by Sector")

if "Sector" in display_df.columns:

    sector_count = display_df["Sector"].value_counts()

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

    fig, ax = plt.subplots(figsize=(11,4))

    ax.bar(
        sector_count.index,
        sector_count.values,
        color=colors[:len(sector_count)]
    )

    ax.set_title("Sector Distribution")
    ax.set_xlabel("Sector")
    ax.set_ylabel("Number of Datasets")

    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    st.pyplot(fig)

st.divider()

# --------------------------------
# Publisher Distribution
# --------------------------------

st.subheader("🏢 Datasets by Publisher")

if "Publisher" in display_df.columns:

    publisher_count = display_df["Publisher"].value_counts()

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

    fig, ax = plt.subplots(figsize=(11,4))

    ax.bar(
        publisher_count.index,
        publisher_count.values,
        color=colors[:len(publisher_count)]
    )

    ax.set_title("Publisher Distribution")
    ax.set_xlabel("Publisher")
    ax.set_ylabel("Number of Datasets")

    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    st.pyplot(fig)

st.divider()

# --------------------------------
# Dataset Table
# --------------------------------

st.subheader("📋 Available Datasets")

st.success(
    f"Showing {len(display_df)} of {len(df)} dataset(s)"
)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# --------------------------------
# Download CSV
# --------------------------------

csv = display_df.to_csv(
    index=False
).encode("utf-8")

if st.download_button(
    label="📥 Download Dataset (CSV)",
    data=csv,
    file_name="datasets.csv",
    mime="text/csv"
):

    st.success("Dataset downloaded successfully.")

st.divider()

st.caption(
    "Dataset Metadata Catalog | Internship Project"
)