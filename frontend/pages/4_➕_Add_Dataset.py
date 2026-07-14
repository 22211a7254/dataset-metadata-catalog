import streamlit as st
import requests
import re
from datetime import date

from config import BASE_URL

API_URL = f"{BASE_URL}/datasets"

# ---------------------------------------
# Page Configuration
# ---------------------------------------
st.set_page_config(
    page_title="Add Dataset",
    page_icon="➕",
    layout="wide"
)

st.title("➕ Add New Dataset")
st.caption("Fill in the dataset details below to add a new dataset.")

# ---------------------------------------
# Dataset Form
# ---------------------------------------
with st.form("add_dataset_form"):

    col1, col2 = st.columns(2)

    with col1:

        dataset_id = st.text_input(
            "Dataset ID *",
            placeholder="Example: DS011"
        )

        dataset_title = st.text_input(
            "Dataset Title *",
            placeholder="Enter dataset title"
        )

        publisher = st.text_input(
            "Publisher *",
            placeholder="Example: Ministry of Health"
        )

        source_platform = st.text_input(
            "Source Platform",
            placeholder="Example: data.gov.in"
        )

        sector = st.text_input(
            "Sector *",
            placeholder="Example: Health"
        )

        geographical_coverage = st.text_input(
            "Geographical Coverage",
            placeholder="Example: India"
        )

        access_level = st.selectbox(
            "Access Level",
            ["Public", "Restricted", "Private"]
        )

        time_granularity = st.text_input(
            "Time Granularity",
            placeholder="Example: Monthly"
        )

        update_frequency = st.text_input(
            "Update Frequency",
            placeholder="Example: Yearly"
        )

        year_range = st.text_input(
            "Year Range",
            placeholder="Example: 2020-2025"
        )

    with col2:

        last_updated = st.date_input(
            "Last Updated",
            value=date.today(),
            max_value=date.today()
        )

        indicators = st.text_input(
            "Indicators",
            placeholder="Example: AQI, PM2.5"
        )

        units = st.text_input(
            "Units",
            placeholder="Example: µg/m³"
        )

        keywords = st.text_input(
            "Keywords",
            placeholder="Example: Air Quality, Pollution"
        )

        file_type = st.selectbox(
            "File Type",
            [
                "CSV",
                "XLSX",
                "JSON",
                "PDF",
                "XML"
            ]
        )

        rows = st.number_input(
            "Rows",
            min_value=1,
            step=1
        )

        columns = st.number_input(
            "Columns",
            min_value=1,
            step=1
        )

        dataset_url = st.text_input(
            "Dataset URL *",
            placeholder="https://example.com/dataset"
        )

    description = st.text_area(
        "Description",
        height=150,
        placeholder="Enter dataset description..."
    )

    submit = st.form_submit_button(
        "💾 Save Dataset",
        use_container_width=True
    )
    
# ---------------------------------------
# Submit
# ---------------------------------------
if submit:

    # Required fields
    if (
        not dataset_id.strip()
        or not dataset_title.strip()
        or not publisher.strip()
        or not sector.strip()
        or not dataset_url.strip()
    ):
        st.error("Please fill all required fields (*)")
        st.stop()

    # Dataset ID Validation
    if not re.fullmatch(r"DS\d{3}", dataset_id.strip()):
        st.error("Dataset ID must be in format DS001, DS002...")
        st.stop()

    # Dataset Title Validation
    if not re.fullmatch(r"[A-Za-z0-9\s().,&/-]+", dataset_title.strip()):
        st.error("Dataset Title contains invalid characters.")
        st.stop()

    # Publisher Validation
    if not re.fullmatch(r"[A-Za-z\s.&()-]+", publisher.strip()):
        st.error("Publisher should contain only letters.")
        st.stop()

    # Sector Validation
    if not re.fullmatch(r"[A-Za-z\s&-]+", sector.strip()):
        st.error("Sector should contain only letters.")
        st.stop()

    # Year Range Validation
    if year_range and not re.fullmatch(r"\d{4}-\d{4}", year_range.strip()):
        st.error("Year Range should be like 2020-2025.")
        st.stop()

    # URL Validation
    if not (
        dataset_url.startswith("http://")
        or dataset_url.startswith("https://")
    ):
        st.error("Enter a valid Dataset URL.")
        st.stop()

    # Rows Validation
    if rows <= 0:
        st.error("Rows should be greater than 0.")
        st.stop()

    # Columns Validation
    if columns <= 0:
        st.error("Columns should be greater than 0.")
        st.stop()

    payload = {
        "Dataset ID": dataset_id.strip(),
        "Dataset Title": dataset_title.strip(),
        "Description": description.strip(),
        "Publisher": publisher.strip(),
        "Source Platform": source_platform.strip(),
        "Sector": sector.strip(),
        "Geographical Coverage": geographical_coverage.strip(),
        "Access Level": access_level,
        "Time Granularity": time_granularity.strip(),
        "Update Frequency": update_frequency.strip(),
        "Year Range": year_range.strip(),
        "Last Updated": last_updated.strftime("%Y-%m-%d"),
        "Indicators": indicators.strip(),
        "Units": units.strip(),
        "Keywords": keywords.strip(),
        "File Type": file_type,
        "Rows": int(rows),
        "Columns": int(columns),
        "Dataset URL": dataset_url.strip()
    }

    try:

        with st.spinner("Saving dataset..."):

            response = requests.post(
                API_URL,
                json=payload
            )

        if response.status_code == 201:

            st.success("✅ Dataset added successfully!")
            st.balloons()

        else:

            try:
                st.error(response.json()["error"])
            except:
                st.error("Unable to add dataset.")

    except requests.exceptions.ConnectionError:
        st.error("Backend server is not running.")

    except Exception as e:
        st.error(f"Error: {e}")