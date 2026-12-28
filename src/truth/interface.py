import streamlit as st
import pandas as pd
import plotly.express as px

from src.truth.predict import predict_record

from src.visualization.theme import (
    apply_sage_theme,
    page_intro,
    style_chart
)


def show_banglatruth():

    apply_sage_theme()

    page_intro(
        "BanglaTruth",
        "Analyze Bangla news headlines and articles using a "
        "machine-learning misinformation classification model.",
        "BANGLAPULSE  /  FACT-CHECKING SUPPORT"
    )

    st.warning(
        "Predictions are preliminary, dataset-based classifications. "
        "They do not independently verify factual claims. "
        "Human verification is required."
    )

    tab_single, tab_batch = st.tabs(
        ["Single Text Analysis", "Batch CSV Analysis"]
    )

    # ---------------------------------
    # SINGLE TEXT ANALYSIS
    # ---------------------------------

    with tab_single:

        with st.container(border=True):

            st.markdown("#### Analyze an Individual News Article")

            title = st.text_input(
                "News Title",
                placeholder="Enter a Bangla news headline..."
            )

            content = st.text_area(
                "News Content",
                placeholder="Paste the Bangla news article here...",
                height=200
            )

            analyze_clicked = st.button(
                "Analyze News",
                type="primary",
                use_container_width=True
            )

        if analyze_clicked:

            if not title.strip() and not content.strip():

                st.warning(
                    "Please enter a title or article content."
                )

            else:

                try:

                    with st.spinner("Analyzing text..."):

                        result = predict_record(
                            title=title,
                            content=content
                        )

                    predicted_label = result["predicted_label"]

                    st.markdown("### Prediction Result")

                    with st.container(border=True):

                        st.metric(
                            "Predicted Category",
                            predicted_label
                        )

                        st.markdown("#### Class Probabilities")

                        probabilities = pd.DataFrame({
                            "Class": list(
                                result["probabilities"].keys()
                            ),
                            "Probability": list(
                                result["probabilities"].values()
                            )
                        })

                        fig = px.bar(
                            probabilities,
                            x="Class",
                            y="Probability",
                            color="Class",
                            color_discrete_map={
                                "FALSE": "#3D9666",
                                "MISLEADING": "#D6A84B",
                                "ALTERED": "#7898B5"
                            },
                            text="Probability"
                        )

                        fig.update_traces(
                            texttemplate="%{text:.1%}",
                            textposition="outside"
                        )

                        fig.update_yaxes(
                            range=[0, 1],
                            tickformat=".0%"
                        )

                        fig = style_chart(fig)

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    # Check whether the top two probabilities
                    # are close to each other.

                    sorted_probs = sorted(
                        result["probabilities"].values(),
                        reverse=True
                    )

                    if sorted_probs[0] - sorted_probs[1] < 0.10:

                        st.warning(
                            "The model's top two class probabilities "
                            "are close. Treat this prediction with "
                            "additional caution."
                        )

                    st.info(
                        "Human verification is required. This result "
                        "is not an independent fact-check."
                    )

                except Exception as e:

                    st.error(f"Prediction failed: {e}")

    # ---------------------------------
    # BATCH CSV ANALYSIS
    # ---------------------------------

    with tab_batch:

        with st.container(border=True):

            st.markdown("#### Analyze Multiple News Articles")

            st.write(
                "Upload a CSV containing a title column and/or "
                "a content/text column."
            )

            uploaded_file = st.file_uploader(
                "Upload CSV",
                type=["csv"],
                key="banglatruth_csv"
            )

        if uploaded_file is not None:

            try:

                df = pd.read_csv(uploaded_file)

                st.markdown("#### Dataset Preview")

                st.dataframe(
                    df.head(),
                    use_container_width=True,
                    hide_index=True
                )

                required_columns = [
                    "title",
                    "content/text"
                ]

                if not any(
                    col in df.columns for col in required_columns
                ):

                    st.error(
                        "CSV must contain a 'title' or "
                        "'content/text' column."
                    )

                elif len(df) == 0:

                    st.warning("The uploaded CSV is empty.")

                elif st.button(
                    "Analyze CSV",
                    type="primary"
                ):

                    results = []

                    progress = st.progress(0)

                    for i, (_, row) in enumerate(df.iterrows()):

                        title_value = row.get("title", "")
                        content_value = row.get("content/text", "")

                        if pd.isna(title_value):
                            title_value = ""

                        if pd.isna(content_value):
                            content_value = ""

                        if (
                            not str(title_value).strip()
                            and not str(content_value).strip()
                        ):

                            results.append({
                                "predicted_label": "EMPTY",
                                "FALSE_probability": None,
                                "MISLEADING_probability": None,
                                "ALTERED_probability": None
                            })

                        else:

                            result = predict_record(
                                title=str(title_value),
                                content=str(content_value)
                            )

                            results.append({
                                "predicted_label":
                                    result["predicted_label"],

                                "FALSE_probability":
                                    result["probabilities"]["FALSE"],

                                "MISLEADING_probability":
                                    result["probabilities"]["MISLEADING"],

                                "ALTERED_probability":
                                    result["probabilities"]["ALTERED"]
                            })

                        progress.progress(
                            (i + 1) / len(df)
                        )

                    result_df = pd.concat(
                        [
                            df.reset_index(drop=True),
                            pd.DataFrame(results)
                        ],
                        axis=1
                    )

                    st.success("Batch analysis completed!")

                    st.dataframe(
                        result_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    csv_data = result_df.to_csv(
                        index=False
                    ).encode("utf-8-sig")

                    st.download_button(
                        "Download Results",
                        data=csv_data,
                        file_name="banglatruth_predictions.csv",
                        mime="text/csv"
                    )

                    st.caption(
                        "Predictions are model outputs and should "
                        "be independently verified."
                    )

            except Exception as e:

                st.error(f"CSV processing failed: {e}")