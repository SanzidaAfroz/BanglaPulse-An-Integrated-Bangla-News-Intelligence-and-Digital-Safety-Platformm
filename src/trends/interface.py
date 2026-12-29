# from pathlib import Path

# import pandas as pd
# import streamlit as st
# import plotly.express as px

# from src.visualization.theme import (
#     apply_sage_theme,
#     page_intro,
#     style_chart
# )


# PROJECT_ROOT = Path(__file__).resolve().parents[2]

# DATA_PATH = (
#     PROJECT_ROOT
#     / "data"
#     / "processed"
#     / "bnad_clustered.parquet"
# )


# @st.cache_data
# def load_trends_data():
#     df = pd.read_parquet(DATA_PATH)

#     df["Parsed_Time"] = pd.to_datetime(
#         df["Parsed_Time"],
#         errors="coerce"
#     )

#     df["Month"] = df["Parsed_Time"].dt.to_period("M").astype(str)
#     df.loc[df["Parsed_Time"].isna(), "Month"] = None

#     df["Cluster"] = df["Cluster"].astype(int)

#     return df


# def show_news_trends():

#     apply_sage_theme()

#     page_intro(
#         "News Trends & Discovery",
#         "Explore Bangla news publication patterns, category distributions, "
#         "and machine-learning-based topic clusters.",
#         "BANGLAPULSE  /  NEWS INTELLIGENCE"
#     )

#     try:
#         df = load_trends_data()

#     except Exception as e:
#         st.error(f"Could not load news dataset: {e}")
#         return

#     # --------------------------------------------------
#     # OVERVIEW METRICS
#     # --------------------------------------------------

#     total_articles = len(df)
#     valid_dates = df["Parsed_Time"].notna().sum()
#     total_categories = df["Broad_Category"].nunique()
#     total_clusters = df["Cluster"].nunique()

#     st.subheader("Dataset Overview")

#     col1, col2, col3, col4 = st.columns(4)

#     col1.metric("Total Articles", f"{total_articles:,}")
#     col2.metric("Articles with Dates", f"{valid_dates:,}")
#     col3.metric("News Categories", total_categories)
#     col4.metric("Topic Clusters", total_clusters)

#     st.markdown("")

#     # --------------------------------------------------
#     # MONTHLY NEWS VOLUME
#     # --------------------------------------------------

#     st.subheader("Publication Activity")

#     with st.container(border=True):

#         st.markdown("#### Monthly News Publication Volume")

#         monthly = (
#             df.dropna(subset=["Parsed_Time"])
#             .groupby("Month")
#             .size()
#             .reset_index(name="Articles")
#             .sort_values("Month")
#         )

#         fig_monthly = px.line(
#             monthly,
#             x="Month",
#             y="Articles",
#             markers=True,
#             title="Number of Published Articles per Month",
#             color_discrete_sequence=["#3D9666"]
#         )

#         fig_monthly.update_traces(
#             line=dict(width=3),
#             marker=dict(size=7)
#         )

#         fig_monthly = style_chart(fig_monthly)

#         st.plotly_chart(
#             fig_monthly,
#             use_container_width=True
#         )

#         st.caption(
#             "Publication volume reflects the available dataset and may "
#             "also be affected by data collection coverage."
#         )

#     # --------------------------------------------------
#     # CATEGORY AND CLUSTER DISTRIBUTION
#     # --------------------------------------------------

#     st.subheader("Content Distribution")

#     col1, col2 = st.columns(2)

#     with col1:

#         with st.container(border=True):

#             st.markdown("#### News Categories")

#             category_counts = (
#                 df["Broad_Category"]
#                 .value_counts()
#                 .reset_index()
#             )

#             category_counts.columns = ["Category", "Articles"]

#             fig_category = px.bar(
#                 category_counts,
#                 x="Category",
#                 y="Articles",
#                 title="Articles Across News Categories",
#                 color_discrete_sequence=["#3D9666"]
#             )

#             fig_category.update_layout(
#                 xaxis_tickangle=-35
#             )

#             fig_category = style_chart(fig_category)

#             st.plotly_chart(
#                 fig_category,
#                 use_container_width=True
#             )

#     with col2:

#         with st.container(border=True):

#             st.markdown("#### Topic Clusters")

#             cluster_counts = (
#                 df["Cluster"]
#                 .value_counts()
#                 .sort_index()
#                 .reset_index()
#             )

#             cluster_counts.columns = ["Cluster", "Articles"]

#             fig_cluster = px.bar(
#                 cluster_counts,
#                 x="Cluster",
#                 y="Articles",
#                 title="Articles in Each ML Cluster",
#                 color_discrete_sequence=["#78A987"]
#             )

#             fig_cluster = style_chart(fig_cluster)

#             st.plotly_chart(
#                 fig_cluster,
#                 use_container_width=True
#             )

#     # --------------------------------------------------
#     # MONTHLY CLUSTER TRENDS
#     # --------------------------------------------------

#     st.subheader("Explore Topic Activity Over Time")

#     with st.container(border=True):

#         available_clusters = sorted(df["Cluster"].unique())

#         selected_cluster = st.selectbox(
#             "Select a topic cluster",
#             available_clusters
#         )

#         cluster_data = df[
#             (df["Cluster"] == selected_cluster)
#             & (df["Parsed_Time"].notna())
#         ]

#         cluster_monthly = (
#             cluster_data
#             .groupby("Month")
#             .size()
#             .reset_index(name="Articles")
#             .sort_values("Month")
#         )

#         if not cluster_monthly.empty:

#             fig_cluster_monthly = px.line(
#                 cluster_monthly,
#                 x="Month",
#                 y="Articles",
#                 markers=True,
#                 title=f"Monthly Article Volume — Cluster {selected_cluster}",
#                 color_discrete_sequence=["#3D9666"]
#             )

#             fig_cluster_monthly.update_traces(
#                 line=dict(width=3),
#                 marker=dict(size=7)
#             )

#             fig_cluster_monthly = style_chart(fig_cluster_monthly)

#             st.plotly_chart(
#                 fig_cluster_monthly,
#                 use_container_width=True
#             )

#         else:
#             st.info("No dated articles available for this cluster.")

#     # --------------------------------------------------
#     # SAMPLE ARTICLES
#     # --------------------------------------------------

#     st.subheader("Explore Cluster Articles")

#     with st.container(border=True):

#         sample_data = df[
#             df["Cluster"] == selected_cluster
#         ]

#         display_columns = [
#             "Title",
#             "Broad_Category",
#             "Parsed_Time"
#         ]

#         st.caption(
#             f"Showing sample articles from Cluster {selected_cluster}."
#         )

#         st.dataframe(
#             sample_data[display_columns].head(20),
#             use_container_width=True,
#             hide_index=True
#         )

#     st.caption(
#         "Note: K-Means clusters represent exploratory groupings of "
#         "similar articles. They are not manually verified news topics."
#     )



from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.visualization.theme import (
    apply_sage_theme,
    page_intro,
    style_chart
)
CLUSTER_LABELS = {
    0: "Crime, Courts & Law Enforcement",
    1: "COVID-19 Cases & Statistics",
    2: "Anti-Drug Operations & Arrests",
    3: "Sports & Cricket",
    4: "General News & Public Affairs",
    5: "Accidents, Violence & Disasters",
    6: "Bangladesh Politics & Political Debates",
    7: "Myanmar Crisis & International Affairs",
    8: "Dengue Outbreak & Cases",
    9: "COVID-19 Trends & Death Statistics"
}

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "bnad_clustered.parquet"
)


# --------------------------------------------------
# BANGLA STOPWORDS
# --------------------------------------------------

BANGLA_STOPWORDS = [
    "এবং", "ও", "এই", "একটি", "এক", "তার", "তাদের",
    "তিনি", "তারা", "তিনি", "যে", "যা", "যার",
    "করে", "করেছেন", "করেন", "হয়েছে", "হবে",
    "হয়", "ছিল", "থেকে", "জন্য", "সঙ্গে",
    "নিয়ে", "মধ্যে", "পরে", "আগে", "আরও",
    "তবে", "কিন্তু", "এতে", "এদিকে", "এবং",
    "বলে", "জানান", "জানিয়েছেন", "মতো",
    "একই", "সব", "অনেক", "কোনো", "কোন",
    "দিকে", "সময়", "দিন", "বছর", "আজ",
    "গত", "আগামী", "এখন", "সেখানে", "এখানে",
    "নিজের", "নিজে", "হয়ে", "হওয়া", "হওয়ার",
    "ছিলেন", "রয়েছে", "রয়েছেন", "দিয়ে",
    "দেওয়া", "পাওয়া", "পারে", "পারেন"
]


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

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


# --------------------------------------------------
# AUTOMATIC CLUSTER INTERPRETATION
# --------------------------------------------------

@st.cache_data(show_spinner="Discovering topics from news articles...")

def analyze_clusters(df):

    working_df = df.copy()

    working_df["Title"] = (
        working_df["Title"]
        .fillna("")
        .astype(str)
    )

    working_df["Content"] = (
        working_df["Content"]
        .fillna("")
        .astype(str)
    )

    # Give headlines extra importance.
    # Limit content length to keep processing manageable.
    documents = (
        working_df["Title"]
        + " "
        + working_df["Title"]
        + " "
        + working_df["Content"].str.slice(0, 1500)
    ).tolist()

    vectorizer = TfidfVectorizer(
        max_features=6000,
        min_df=5,
        max_df=0.85,
        ngram_range=(1, 2),
        sublinear_tf=True,
        stop_words=BANGLA_STOPWORDS,
        token_pattern=r"(?u)\b\w\w+\b"
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    feature_names = vectorizer.get_feature_names_out()

    topic_info = {}

    for cluster_id in sorted(working_df["Cluster"].unique()):

        positions = np.flatnonzero(
            working_df["Cluster"].to_numpy() == cluster_id
        )

        cluster_matrix = tfidf_matrix[positions]

        # Find the most representative keywords.
        mean_scores = np.asarray(
            cluster_matrix.mean(axis=0)
        ).ravel()

        top_indices = mean_scores.argsort()[::-1][:8]

        keywords = [
            feature_names[i]
            for i in top_indices
            if mean_scores[i] > 0
        ]

        topic_name = CLUSTER_LABELS.get(
            int(cluster_id),
            "Uncategorized News"
                
            )
        topic_label = f"Cluster {cluster_id} — {topic_name}"
            

        # Find articles closest to the cluster's average
        # TF-IDF representation.
        centroid = np.asarray(
            cluster_matrix.mean(axis=0))

        similarities = cosine_similarity(
            cluster_matrix,
            centroid
        ).ravel()

        best_local_positions = similarities.argsort()[::-1][:5]

        representative_positions = positions[
            best_local_positions
        ]

        sample_headlines = (
            working_df.iloc[representative_positions]["Title"]
            .drop_duplicates()
            .head(5)
            .tolist()
        )

        topic_info[int(cluster_id)] = {
            "label": topic_label,
            "keywords": keywords,
            "articles": len(positions),
            "headlines": sample_headlines
        }

    return topic_info


# --------------------------------------------------
# MAIN PAGE
# --------------------------------------------------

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
    # GENERATE TOPIC INFORMATION
    # --------------------------------------------------

    try:

        topic_info = analyze_clusters(df)

    except Exception as e:

        st.error(f"Could not generate topic descriptions: {e}")
        return

    # --------------------------------------------------
    # TOPIC DISCOVERY
    # --------------------------------------------------

    st.subheader("Discover News Topics")

    st.caption(
        "Explore the automatically extracted keywords and representative "
        "headlines from each machine-learning cluster."
    )

    for cluster_id, info in topic_info.items():

        with st.expander(
            f"{info['label']}  ·  {info['articles']:,} articles"
        ):

            st.markdown("**Topic description**")

            st.write(
                f"This cluster mainly contains articles related to "
                f"{CLUSTER_LABELS.get(cluster_id, 'various news topics').lower()}."
            )

            st.markdown("**Representative news headlines**")

            for headline in info["headlines"]:

                st.markdown(f"- {headline}")

            st.caption(
                "Topic description is automatically derived from "
                "article text and is not manually verified."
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

            st.markdown("#### Topic Distribution")

            cluster_counts = (
                df["Cluster"]
                .value_counts()
                .sort_index()
                .reset_index()
            )

            cluster_counts.columns = ["Cluster", "Articles"]

            cluster_counts["Topic"] = cluster_counts[
                "Cluster"
            ].map(
                lambda x: topic_info[int(x)]["label"]
            )

            fig_cluster = px.bar(
                cluster_counts,
                x="Cluster",
                y="Articles",
                title="Articles in Each ML Cluster",
                color_discrete_sequence=["#78A987"]
            )

            fig_cluster.update_layout(
                xaxis_tickangle=-40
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

        available_clusters = sorted(topic_info.keys())

        selected_cluster = st.selectbox(
            "Select a topic cluster",
            available_clusters,
            format_func=lambda x: f"Cluster {x}"
        )

        selected_topic = topic_info[selected_cluster]["label"]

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
                title=f"Monthly Publication Activity — {selected_topic}",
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

            st.info("No dated articles available for this topic.")

    # --------------------------------------------------
    # REPRESENTATIVE ARTICLES
    # --------------------------------------------------

    # --------------------------------------------------
# REPRESENTATIVE ARTICLES
# --------------------------------------------------

    st.subheader("Explore Topic Articles")

    with st.container(border=True):

        st.markdown(f"#### Cluster {selected_cluster}")

        sample_data = df[
           df["Cluster"] == selected_cluster
        ].copy()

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
            hide_index=True,
            column_config={
               "Title": "News Headline",
               "Broad_Category": "Category",
               "Parsed_Time": st.column_config.DateColumn(
                   "Publication Date",
                   format="DD MMM YYYY"
                )
            }
        )

    # --------------------------------------------------
    # DISCLAIMER
    # --------------------------------------------------

    st.caption(
        "Note: K-Means clusters are exploratory groupings of similar "
        "articles. Keywords and topic descriptions are automatically "
        "extracted from the text and are not manually verified news topics. "
        "A cluster may contain multiple related themes."
    )
