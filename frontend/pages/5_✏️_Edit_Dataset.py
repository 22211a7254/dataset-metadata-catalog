import streamlit as st
import requests

from config import BASE_URL, LAYOUT


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Edit Dataset",
    page_icon="✏️",
    layout=LAYOUT
)


st.title("✏️ Edit Dataset")
st.caption("Update all metadata information of an existing dataset.")


# --------------------------------
# Load Dataset
# --------------------------------

dataset_id = st.text_input(
    "Dataset ID",
    placeholder="Example: DS001"
)


if st.button(
    "📂 Load Dataset",
    use_container_width=True
):

    if not dataset_id.strip():

        st.warning("Please enter Dataset ID.")

    else:

        try:

            with st.spinner("Loading dataset..."):

                response = requests.get(
                    f"{BASE_URL}/datasets/{dataset_id}"
                )


            if response.status_code == 200:

                st.session_state["dataset"] = response.json()

                st.success(
                    "Dataset loaded successfully."
                )


            else:

                st.error(
                    "Dataset not found."
                )


        except requests.exceptions.ConnectionError:

            st.error(
                "Backend server is not running."
            )


# --------------------------------
# Edit Dataset Form
# --------------------------------

if "dataset" in st.session_state:


    data = st.session_state["dataset"]


    st.divider()

    st.subheader(
        "📝 Update Dataset Information"
    )


    with st.form("update_dataset_form"):


        col1, col2 = st.columns(2)


        # -----------------------------
        # Column 1
        # -----------------------------

        with col1:


            dataset_title = st.text_input(
                "Dataset Title *",
                value=data.get(
                    "Dataset Title",
                    ""
                )
            )


            publisher = st.text_input(
                "Publisher *",
                value=data.get(
                    "Publisher",
                    ""
                )
            )


            source_platform = st.text_input(
                "Source Platform",
                value=data.get(
                    "Source Platform",
                    ""
                )
            )


            sector = st.text_input(
                "Sector *",
                value=data.get(
                    "Sector",
                    ""
                )
            )


            geographical_coverage = st.text_input(
                "Geographical Coverage",
                value=data.get(
                    "Geographical Coverage",
                    ""
                )
            )


            access_level = st.selectbox(
                "Access Level",
                [
                    "Public",
                    "Restricted",
                    "Private"
                ],
                index=[
                    "Public",
                    "Restricted",
                    "Private"
                ].index(
                    data.get(
                        "Access Level",
                        "Public"
                    )
                )
                if data.get(
                    "Access Level",
                    "Public"
                ) in [
                    "Public",
                    "Restricted",
                    "Private"
                ]
                else 0
            )


            time_granularity = st.text_input(
                "Time Granularity",
                value=data.get(
                    "Time Granularity",
                    ""
                )
            )


            update_frequency = st.text_input(
                "Update Frequency",
                value=data.get(
                    "Update Frequency",
                    ""
                )
            )


            year_range = st.text_input(
                "Year Range",
                value=data.get(
                    "Year Range",
                    ""
                )
            )



        # -----------------------------
        # Column 2
        # -----------------------------

        with col2:


            last_updated = st.text_input(
                "Last Updated",
                value=data.get(
                    "Last Updated",
                    ""
                )
            )


            indicators = st.text_input(
                "Indicators",
                value=data.get(
                    "Indicators",
                    ""
                )
            )


            units = st.text_input(
                "Units",
                value=data.get(
                    "Units",
                    ""
                )
            )


            keywords = st.text_input(
                "Keywords",
                value=data.get(
                    "Keywords",
                    ""
                )
            )


            file_type = st.selectbox(
                "File Type",
                [
                    "CSV",
                    "XLSX",
                    "JSON",
                    "PDF",
                    "XML"
                ],
                index=[
                    "CSV",
                    "XLSX",
                    "JSON",
                    "PDF",
                    "XML"
                ].index(
                    data.get(
                        "File Type",
                        "CSV"
                    )
                )
                if data.get(
                    "File Type",
                    "CSV"
                ) in [
                    "CSV",
                    "XLSX",
                    "JSON",
                    "PDF",
                    "XML"
                ]
                else 0
            )


            rows = st.number_input(
                "Rows",
                min_value=1,
                value=int(
                    data.get(
                        "Rows",
                        1
                    )
                )
            )


            columns = st.number_input(
                "Columns",
                min_value=1,
                value=int(
                    data.get(
                        "Columns",
                        1
                    )
                )
            )


            dataset_url = st.text_input(
                "Dataset URL *",
                value=data.get(
                    "Dataset URL",
                    ""
                )
            )



        description = st.text_area(
            "Description",
            value=data.get(
                "Description",
                ""
            ),
            height=150
        )



        submit = st.form_submit_button(
            "💾 Update Dataset",
            use_container_width=True
        )



    # --------------------------------
    # Update API Call
    # --------------------------------

    if submit:


        if not dataset_title.strip():

            st.error(
                "Dataset Title is required."
            )

            st.stop()



        payload = {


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

            "Last Updated": last_updated.strip(),

            "Indicators": indicators.strip(),

            "Units": units.strip(),

            "Keywords": keywords.strip(),

            "File Type": file_type,

            "Rows": int(rows),

            "Columns": int(columns),

            "Dataset URL": dataset_url.strip()

        }



        try:


            with st.spinner(
                "Updating dataset..."
            ):


                response = requests.put(

                    f"{BASE_URL}/datasets/{dataset_id}",

                    json=payload

                )



            if response.status_code == 200:


                st.success(
                    "✅ Dataset updated successfully."
                )


                # reload updated data

                updated = requests.get(
                    f"{BASE_URL}/datasets/{dataset_id}"
                )


                if updated.status_code == 200:

                    st.session_state["dataset"] = updated.json()



            else:

                st.error(
                    "Update failed."
                )



        except requests.exceptions.ConnectionError:


            st.error(
                "Backend server is not running."
            )


        except Exception as e:


            st.error(
                f"Error: {e}"
            )