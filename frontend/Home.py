import streamlit as st

st.set_page_config(
    page_title="Dataset Metadata Catalog",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 Dataset Metadata Catalog")

st.markdown("""
Welcome to the **Dataset Metadata Catalog System**.

This application helps users manage dataset metadata efficiently.

### Features

- 📋 View all datasets
- ➕ Add new datasets
- ✏️ Edit existing datasets
- 🔍 Search datasets
- 📊 Dashboard with statistics

👈 Select a page from the sidebar to begin.
""")