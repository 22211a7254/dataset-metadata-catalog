import streamlit as st
import requests
from config import BASE_URL, LAYOUT

st.set_page_config(
    page_title="Edit Dataset",
    page_icon="✏️",
    layout="wide"
)


st.title("✏️ Edit Dataset")
st.write("Update the information of an existing dataset.")

st.info("Enter the Dataset ID and click **Load Dataset** to edit its details.")

dataset_id = st.text_input(
    "Dataset ID",
    placeholder="Example: DS001"
)

# Load Dataset

if st.button("📂 Load Dataset", use_container_width=True):

    if not dataset_id.strip():
        st.warning("Please enter a Dataset ID.")
    else:

        with st.spinner("Loading dataset..."):

            try:
                response = requests.get(
                    f"{BASE_URL}/datasets/{dataset_id}"
                )

                if response.status_code == 200:
                    st.session_state["dataset"] = response.json()
                    st.success("Dataset loaded successfully.")

                else:
                    st.error("Dataset not found.")

            except Exception:
                st.error("Backend server is not running.")

# Edit Form

if "dataset" in st.session_state:

    data = st.session_state["dataset"]

    st.divider()

    st.subheader("📝 Update Dataset Information")

    with st.form("update_form"):

        col1, col2 = st.columns(2)

        with col1:

            dataset_title = st.text_input(
                "Dataset Title",
                value=data.get("Dataset Title", "")
            )

            publisher = st.text_input(
                "Publisher",
                value=data.get("Publisher", "")
            )

            sector = st.text_input(
                "Sector",
                value=data.get("Sector", "")
            )

        with col2:

            keywords = st.text_input(
                "Keywords",
                value=data.get("Keywords", "")
            )

            dataset_url = st.text_input(
                "Dataset URL",
                value=data.get("Dataset URL", "")
            )

        description = st.text_area(
            "Description",
            value=data.get("Description", ""),
            height=120
        )

        submitted = st.form_submit_button(
            "💾 Update Dataset",
            use_container_width=True
        )

    if submitted:

        if dataset_title.strip() == "":
            st.error("Dataset Title cannot be empty.")

        else:

            payload = {

                "Dataset Title": dataset_title,
                "Description": description,
                "Publisher": publisher,
                "Sector": sector,
                "Keywords": keywords,
                "Dataset URL": dataset_url

            }

            try:

                with st.spinner("Updating dataset..."):

                    response = requests.put(
                        f"{BASE_URL}/datasets/{dataset_id}",
                        json=payload
                    )

                if response.status_code == 200:
                    st.success("Dataset updated successfully.")

                else:
                    st.error("Update failed.")

            except Exception:
                st.error("Backend server is not running.")