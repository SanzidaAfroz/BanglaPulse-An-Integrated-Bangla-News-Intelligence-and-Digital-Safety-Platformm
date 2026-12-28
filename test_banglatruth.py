
import streamlit as st

st.set_page_config(page_title="BanglaTruth Test")

st.title("BanglaTruth Debug")

st.write("Step 1: Streamlit is running.")

from src.truth.interface import show_banglatruth

st.write("Step 2: Interface imported successfully.")

show_banglatruth()

st.write("Step 3: Interface function executed.")
