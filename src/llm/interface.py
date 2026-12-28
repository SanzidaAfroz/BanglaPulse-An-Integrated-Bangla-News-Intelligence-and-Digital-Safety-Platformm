
import streamlit as st

from src.llm.data_summaries import (
    get_news_trends_summary,
    get_banglatruth_summary,
    get_banglasafe_summary
)

from src.llm.insights import generate_platform_insights


def show_ai_insights():

    st.title("AI Insights")
    st.markdown(
        "### Intelligent analysis of BanglaPulse data"
    )

    st.write(
        "Generate an analytical report using news trends, "
        "BanglaTruth, and BanglaSafe statistics."
    )

    st.info(
        "AI Insights interprets existing dataset statistics "
        "and machine-learning results. It does not independently "
        "verify facts or make final moderation decisions."
    )

    st.divider()

    st.subheader("Available Analysis Modules")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📰 News Trends")
        st.caption(
            "Publication patterns, categories, and article clusters."
        )

    with col2:
        st.markdown("### 🔎 BanglaTruth")
        st.caption(
            "Misinformation classification performance and findings."
        )

    with col3:
        st.markdown("### 🛡️ BanglaSafe")
        st.caption(
            "Potential harmful-content classification performance."
        )

    st.divider()

    st.subheader("Generate Analytical Report")

    st.write(
        "Click below to ask Gemini to analyze the latest "
        "available statistics from all three modules."
    )

    if st.button(
        "✨ Generate AI Insights",
        use_container_width=True,
        type="primary"
    ):

        try:
            with st.spinner(
                "Analyzing BanglaPulse data... Please wait."
            ):

                trend_summary = get_news_trends_summary()
                truth_summary = get_banglatruth_summary()
                safety_summary = get_banglasafe_summary()

                report = generate_platform_insights(
                    trend_summary=trend_summary,
                    truth_summary=truth_summary,
                    safety_summary=safety_summary
                )

            st.session_state["banglapulse_ai_report"] = report

            st.success("Your analytical report is ready!")

        except Exception as error:
            st.error(
                "Unable to generate AI Insights. "
                "Please try again later."
            )
            st.caption(f"Technical details: {error}")

    report = st.session_state.get(
        "banglapulse_ai_report"
    )

    if report:

        st.divider()

        st.subheader("📊 BanglaPulse Analytical Report")

        st.markdown(report)

        st.download_button(
            label="⬇️ Download Report",
            data=report,
            file_name="banglapulse_ai_insights.md",
            mime="text/markdown",
            use_container_width=True
        )

        st.caption(
            "Generated using Gemini based on the available "
            "BanglaPulse module summaries. Review findings "
            "before making decisions."
        )
