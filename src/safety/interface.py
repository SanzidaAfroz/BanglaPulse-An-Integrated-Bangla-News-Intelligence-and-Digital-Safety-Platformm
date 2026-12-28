import streamlit as st
import pandas as pd
import plotly.express as px

from src.safety.predict import predict_record

from src.visualization.theme import (
    apply_sage_theme,
    page_intro,
    style_chart
)


def show_banglasafe():

    apply_sage_theme()

    page_intro(
        "BanglaSafe",
        "Screen Bangla text for potentially hateful content "
        "using a machine-learning classification model.",
        "BANGLAPULSE  /  CONTENT SAFETY"
    )

    st.warning(
        "BanglaSafe is a screening tool. Its predictions are not "
        "definitive judgments and require human review. "
        "Do not use its output for automatic punishment or censorship."
    )

    tab_single, tab_batch = st.tabs(
        ["Single Text Analysis", "Batch CSV Analysis"]
    )

    # ---------------------------------
    # SINGLE TEXT ANALYSIS
    # ---------------------------------

    with tab_single:

        with st.container(border=True):

            st.markdown("#### Analyze an Individual Text")

            text = st.text_area(
                "Enter Bangla Text",
                placeholder="এখানে বাংলা লেখা লিখুন...",
                height=180
            )

            analyze_clicked = st.button(
                "Analyze Text",
                type="primary",
                use_container_width=True
            )

        if analyze_clicked:

            if not text.strip():

                st.warning("Please enter some text.")

            else:

                try:

                    with st.spinner("Analyzing text..."):

                        result = predict_record(text)

                    st.markdown("### Prediction Result")

                    with st.container(border=True):

                        if result["predicted_label"] == "HATE":

                            st.error(
                                "Potentially Hateful Content Detected"
                            )

                        else:

                            st.success(
                                "No Hate Speech Detected by the Model"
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
                                "HATE": "#C66C5B",
                                "NON-HATE": "#3D9666"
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

                        st.caption(
                            f"Detection threshold: "
                            f"{result['threshold']:.2f}"
                        )

                    st.info(
                        "Human review is required. The prediction "
                        "should not be used for automatic punishment "
                        "or censorship."
                    )

                except Exception as e:

                    st.error(f"Prediction failed: {e}")

    # ---------------------------------
    # BATCH CSV ANALYSIS
    # ---------------------------------

    with tab_batch:

        with st.container(border=True):

            st.markdown("#### Analyze Multiple Texts")

            st.write(
                "Upload a CSV containing a column named 'sentence'."
            )

            uploaded_file = st.file_uploader(
                "Upload CSV",
                type=["csv"],
                key="banglasafe_csv"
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

                if "sentence" not in df.columns:

                    st.error(
                        "CSV must contain a 'sentence' column."
                    )

                elif len(df) == 0:

                    st.warning("The uploaded CSV is empty.")

                elif st.button(
                    "Analyze CSV",
                    type="primary"
                ):

                    results = []

                    progress = st.progress(0)

                    for i, sentence in enumerate(df["sentence"]):

                        if (
                            pd.isna(sentence)
                            or not str(sentence).strip()
                        ):

                            results.append({
                                "predicted_label": "EMPTY",
                                "NON_HATE_probability": None,
                                "HATE_probability": None
                            })

                        else:

                            result = predict_record(
                                str(sentence)
                            )

                            results.append({
                                "predicted_label":
                                    result["predicted_label"],

                                "NON_HATE_probability":
                                    result["probabilities"]["NON-HATE"],

                                "HATE_probability":
                                    result["probabilities"]["HATE"]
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
                        file_name="banglasafe_predictions.csv",
                        mime="text/csv"
                    )

                    st.caption(
                        "Potentially harmful content should be "
                        "reviewed by a person before any action."
                    )

            except Exception as e:

                st.error(f"CSV processing failed: {e}")