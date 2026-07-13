import streamlit as st
import requests
import pandas as pd
from config import BASE_URL, LAYOUT

# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Search Dataset",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Search Dataset")
st.write("Search datasets using Dataset ID, Title, Publisher, Sector or Keywords.")



# -----------------------------------
# Search Box
# -----------------------------------
keyword = st.text_input(
    "Search Keyword",
    placeholder="e.g. Health, Education, Tourism..."
)

# -----------------------------------
# Search Button
# -----------------------------------
if st.button("🔍 Search", use_container_width=False):

    if keyword.strip() == "":
        st.warning("Please enter a keyword to search.")
        st.stop()

    try:

        response = requests.get(
            f"{BASE_URL}/search",
            params={"keyword": keyword}
        )

        if response.status_code == 200:

            data = response.json()

            if len(data) == 0:

                st.info("No matching datasets found.")

            else:

                df = pd.DataFrame(data)

                st.success(f"Found **{len(df)}** matching dataset(s).")

                st.markdown("---")

                st.subheader("📋 Search Results")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                csv = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇ Download Search Results",
                    data=csv,
                    file_name="search_results.csv",
                    mime="text/csv"
                )

        else:

            st.error("Search request failed.")

    except requests.exceptions.ConnectionError:

        st.error("Backend server is not running.")

    except Exception as e:

        st.error(f"Error: {e}")