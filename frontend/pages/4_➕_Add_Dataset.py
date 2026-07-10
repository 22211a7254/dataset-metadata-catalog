import streamlit as st
import requests
from config import BASE_URL, LAYOUT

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
st.write(
    "Fill in the dataset details below and click **Save Dataset** to add a new dataset to the catalog."
)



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
            placeholder="Example: 2019-2025"
        )

    with col2:

        last_updated = st.date_input("Last Updated")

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

        file_type = st.text_input(
            "File Type",
            placeholder="Example: CSV"
        )

        rows = st.number_input(
            "Rows",
            min_value=0,
            step=1
        )

        columns = st.number_input(
            "Columns",
            min_value=0,
            step=1
        )

        dataset_url = st.text_input(
            "Dataset URL *",
            placeholder="https://..."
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

    # Required Field Validation
    if (
        not dataset_id
        or not dataset_title
        or not publisher
        or not sector
        or not dataset_url
    ):
        st.error("Please fill all required fields marked with *.")

    else:

        payload = {
            "Dataset ID": dataset_id,
            "Dataset Title": dataset_title,
            "Description": description,
            "Publisher": publisher,
            "Source Platform": source_platform,
            "Sector": sector,
            "Geographical Coverage": geographical_coverage,
            "Access Level": access_level,
            "Time Granularity": time_granularity,
            "Update Frequency": update_frequency,
            "Year Range": year_range,
            "Last Updated": str(last_updated),
            "Indicators": indicators,
            "Units": units,
            "Keywords": keywords,
            "File Type": file_type,
            "Rows": rows,
            "Columns": columns,
            "Dataset URL": dataset_url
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
            st.error("❌ Backend server is not running.")

        except Exception as e:
            st.error(f"Error: {e}")