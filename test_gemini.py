
import streamlit as st

from src.llm.gemini_client import generate_response


st.set_page_config(
    page_title="Gemini Connection Test",
    page_icon="🤖"
)

st.title("BanglaPulse | Gemini Connection Test")

st.write("Testing the Gemini API connection...")

try:

    response = generate_response(
        prompt=(
            "Introduce BanglaPulse in 3 short sentences. "
            "It is a Bangla AI platform with news trend analysis, "
            "misinformation classification, and hate-speech screening."
        ),
        system_instruction=(
            "You are an AI assistant for BanglaPulse. "
            "Be concise, accurate, and do not claim that ML "
            "predictions independently verify facts."
        )
    )

    st.success("Gemini API connected successfully!")

    st.subheader("Gemini Response")

    st.write(response)

except Exception as e:

    st.error("Gemini connection test failed.")

    st.exception(e)
