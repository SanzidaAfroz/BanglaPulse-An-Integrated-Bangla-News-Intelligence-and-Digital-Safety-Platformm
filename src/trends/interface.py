from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

from src.visualization.theme import (
    apply_sage_theme,
    page_intro,
    style_chart
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "bnad_clustered.parquet"
)


@st.cache_data
def load_trends_data():
    df = pd.read_parquet(DATA_PATH)

    df["Parsed_Time"] = pd.to_datetime(
        df["Parsed_Time"],
        errors="coerce"
    )

    df["Month"] = df["Parsed_Time"].dt.to_period("M").astype(str)
    df.loc[df["Parsed_Time"].isna(), "Month"] = None

    df["Cluster"] = df["Cluster"].astype(int)

    return df


def show_news_trends():

    apply_sage_theme()

    page_intro(
        "News Trends & Discovery",
        "Explore Bangla news publication patterns, category distributions, "
        "and machine-learning-based topic clusters.",
        "BANGLAPULSE  /  NEWS INTELLIGENCE"
    )

    try:
        df = load_trends_data()

    except Exception as e:
        st.error(f"Could not load news dataset: {e}")
        return

    # --------------------------------------------------
    # OVERVIEW METRICS
    # --------------------------------------------------

    total_articles = len(df)
    valid_dates = df["Parsed_Time"].notna().sum()
    total_categories = df["Broad_Category"].nunique()
    total_clusters = df["Cluster"].nunique()

    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Articles", f"{total_articles:,}")
    col2.metric("Articles with Dates", f"{valid_dates:,}")
    col3.metric("News Categories", total_categories)
    col4.metric("Topic Clusters", total_clusters)

    st.markdown("")

    # --------------------------------------------------
    # MONTHLY NEWS VOLUME
    # --------------------------------------------------

    st.subheader("Publication Activity")

    with st.container(border=True):

        st.markdown("#### Monthly News Publication Volume")

        monthly = (
            df.dropna(subset=["Parsed_Time"])
            .groupby("Month")
            .size()
            .reset_index(name="Articles")
            .sort_values("Month")
        )

        fig_monthly = px.line(
            monthly,
            x="Month",
            y="Articles",
            markers=True,
            title="Number of Published Articles per Month",
            color_discrete_sequence=["#3D9666"]
        )

        fig_monthly.update_traces(
            line=dict(width=3),
            marker=dict(size=7)
        )

        fig_monthly = style_chart(fig_monthly)

        st.plotly_chart(
            fig_monthly,
            use_container_width=True
        )

        st.caption(
            "Publication volume reflects the available dataset and may "
            "also be affected by data collection coverage."
        )

    # --------------------------------------------------
    # CATEGORY AND CLUSTER DISTRIBUTION
    # --------------------------------------------------

    st.subheader("Content Distribution")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("#### News Categories")

            category_counts = (
                df["Broad_Category"]
                .value_counts()
                .reset_index()
            )

            category_counts.columns = ["Category", "Articles"]

            fig_category = px.bar(
                category_counts,
                x="Category",
                y="Articles",
                title="Articles Across News Categories",
                color_discrete_sequence=["#3D9666"]
            )

            fig_category.update_layout(
                xaxis_tickangle=-35
            )

            fig_category = style_chart(fig_category)

            st.plotly_chart(
                fig_category,
                use_container_width=True
            )

    with col2:

        with st.container(border=True):

            st.markdown("#### Topic Clusters")

            cluster_counts = (
                df["Cluster"]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            cluster_counts.columns = ["Cluster", "Articles"]

            fig_cluster = px.bar(
                cluster_counts,
                x="Cluster",
                y="Articles",
                title="Articles in Each ML Cluster",
                color_discrete_sequence=["#78A987"]
            )

            fig_cluster = style_chart(fig_cluster)

            st.plotly_chart(
                fig_cluster,
                use_container_width=True
            )

    # --------------------------------------------------
    # MONTHLY CLUSTER TRENDS
    # --------------------------------------------------

    st.subheader("Explore Topic Activity Over Time")

    with st.container(border=True):

        available_clusters = sorted(df["Cluster"].unique())

        selected_cluster = st.selectbox(
            "Select a topic cluster",
            available_clusters
        )

        cluster_data = df[
            (df["Cluster"] == selected_cluster)
            & (df["Parsed_Time"].notna())
        ]

        cluster_monthly = (
            cluster_data
            .groupby("Month")
            .size()
            .reset_index(name="Articles")
            .sort_values("Month")
        )

        if not cluster_monthly.empty:

            fig_cluster_monthly = px.line(
                cluster_monthly,
                x="Month",
                y="Articles",
                markers=True,
                title=f"Monthly Article Volume — Cluster {selected_cluster}",
                color_discrete_sequence=["#3D9666"]
            )

            fig_cluster_monthly.update_traces(
                line=dict(width=3),
                marker=dict(size=7)
            )

            fig_cluster_monthly = style_chart(fig_cluster_monthly)

            st.plotly_chart(
                fig_cluster_monthly,
                use_container_width=True
            )

        else:
            st.info("No dated articles available for this cluster.")

    # --------------------------------------------------
    # SAMPLE ARTICLES
    # --------------------------------------------------

    st.subheader("Explore Cluster Articles")

    with st.container(border=True):

        sample_data = df[
            df["Cluster"] == selected_cluster
        ]

        display_columns = [
            "Title",
            "Broad_Category",
            "Parsed_Time"
        ]

        st.caption(
            f"Showing sample articles from Cluster {selected_cluster}."
        )

        st.dataframe(
            sample_data[display_columns].head(20),
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Note: K-Means clusters represent exploratory groupings of "
        "similar articles. They are not manually verified news topics."
    )