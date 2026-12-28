import streamlit as st
from src.llm.interface import show_ai_insights

st.set_page_config(
    page_title="BanglaPulse | AI Insights",
    page_icon="🇧🇩",
    layout="wide"
)

show_ai_insights()