
import streamlit as st
from google import genai

MODEL_NAME = "gemini-3.5-flash-lite"


def get_gemini_client():

    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY was not found in "
            ".streamlit/secrets.toml"
        )

    return genai.Client(api_key=api_key)


def generate_response(prompt, system_instruction=None):

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    with get_gemini_client() as client:

        interaction = client.interactions.create(
            model=MODEL_NAME,
            input=prompt,
            system_instruction=system_instruction,
            generation_config={
                "temperature": 0.4,
                "max_output_tokens": 4096
            }
        )

    response_text = interaction.output_text

    if not response_text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return response_text
