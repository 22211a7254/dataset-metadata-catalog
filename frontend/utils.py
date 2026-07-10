import streamlit as st
import pandas as pd


# ==========================
# Success Message
# ==========================
def show_success(message):
    st.success(message)


# ==========================
# Error Message
# ==========================
def show_error(message):
    st.error(message)


# ==========================
# Warning Message
# ==========================
def show_warning(message):
    st.warning(message)


# ==========================
# Information Message
# ==========================
def show_info(message):
    st.info(message)


# ==========================
# Convert JSON to DataFrame
# ==========================
def to_dataframe(data):

    if not data:
        return pd.DataFrame()

    return pd.DataFrame(data)