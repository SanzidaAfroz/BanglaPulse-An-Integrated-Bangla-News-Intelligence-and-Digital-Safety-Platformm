
import streamlit as st

from src.safety.interface import show_banglasafe

st.set_page_config(
    page_title="BanglaSafe Test",
    page_icon="🛡️",
    layout="wide"
)

show_banglasafe()
