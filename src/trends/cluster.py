
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.cluster import KMeans
import pandas as pd
import numpy as np
from pathlib import Path
from src.trends.text_cleaning import clean_bangla_text

PROJECT_ROOT = Path(__file__).resolve().parents[2]

from src.trends.prepare import (
    load_bnad_data,
    prepare_article_text
)




def create_tfidf_features(texts):
    cleaned_texts = texts.apply(clean_bangla_text)

    vectorizer = TfidfVectorizer(
        tokenizer=str.split,
        preprocessor=None,
        token_pattern=None,
        lowercase=False,
        max_features=20000,
        ngram_range=(1, 2),
        min_df=5,
        max_df=0.90,
        sublinear_tf=True,
        norm="l2"
    )

    tfidf_matrix = vectorizer.fit_transform(cleaned_texts)

    return vectorizer, tfidf_matrix




def reduce_dimensions(tfidf_matrix, n_components=100):
    svd = TruncatedSVD(
        n_components=n_components,
        n_iter=7,
        random_state=42
    )

    reduced_features = svd.fit_transform(tfidf_matrix)

    explained_variance = (
        svd.explained_variance_ratio_.sum()
    )

    return svd, reduced_features, explained_variance

def perform_clustering(reduced_features, n_clusters=10):
    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10,
        max_iter=300
    )

    cluster_labels = kmeans.fit_predict(reduced_features)

    return kmeans, cluster_labels


if __name__ == "__main__":
    df = load_bnad_data()
    clustering_data = prepare_article_text(df)

    print("Starting TF-IDF vectorization...")

    vectorizer, tfidf_matrix = create_tfidf_features(
        clustering_data["article_text"]
    )

    print("TF-IDF shape:", tfidf_matrix.shape)

    print("\nStarting dimensionality reduction...")

    svd, reduced_features, explained_variance = (
        reduce_dimensions(tfidf_matrix)
    )

    print("Reduced feature shape:", reduced_features.shape)

    print(
        "Explained variance ratio:",
        round(explained_variance, 4)
    )

    print("\nStarting K-Means clustering...")

    kmeans, cluster_labels = perform_clustering(
        reduced_features,
        n_clusters=10
    )

    clustering_data["Cluster"] = cluster_labels

    print("\nClustering completed.")
    print("\nCluster distribution:")
    print(
        clustering_data["Cluster"]
        .value_counts()
        .sort_index()
    )

    print("\nCluster sizes:")
    print(
        clustering_data["Cluster"]
        .value_counts(normalize=True)
        .sort_index()
        .mul(100)
        .round(2)
    )

    print("\n" + "=" * 65)
    print("SAMPLE ARTICLES FROM EACH CLUSTER")
    print("=" * 65)

    for cluster_id in sorted(clustering_data["Cluster"].unique()):

        cluster_articles = clustering_data[
            clustering_data["Cluster"] == cluster_id
        ]

        print(f"\nCLUSTER {cluster_id}")
        print("Total articles:", len(cluster_articles))

        samples = cluster_articles.sample(
            n=min(5, len(cluster_articles)),
            random_state=42
        )

        for i, (_, row) in enumerate(samples.iterrows(), start=1):
            print(f"\n{i}. {row['Title']}")
            print("Category:", row["Broad_Category"])

    print("\n" + "=" * 65)
    print("BROAD CATEGORY DISTRIBUTION BY CLUSTER")
    print("=" * 65)

    category_distribution = pd.crosstab(
        clustering_data["Cluster"],
        clustering_data["Broad_Category"]
    )

    print(category_distribution)




print("\n" + "=" * 65)
print("TOP TERMS AND CATEGORIES BY CLUSTER")
print("=" * 65)

feature_names = vectorizer.get_feature_names_out()

for cluster_id in sorted(clustering_data["Cluster"].unique()):

    mask = (
            clustering_data["Cluster"].values == cluster_id
    )

        # Calculate average TF-IDF for this cluster
    cluster_tfidf = tfidf_matrix[mask].mean(axis=0)
    cluster_tfidf = np.asarray(cluster_tfidf).ravel()

    top_indices = cluster_tfidf.argsort()[-10:][::-1]
    top_terms = feature_names[top_indices]

    cluster_df = clustering_data.loc[mask]

    top_categories = (
        cluster_df["Broad_Category"]
        .value_counts(normalize=True)
        .head(3)
        .mul(100)
        .round(2)
    )

    print(f"\nCLUSTER {cluster_id}")
    print("Articles:", len(cluster_df))
    print("Top terms:", ", ".join(top_terms))

    print("Top categories:")
    print(top_categories.to_string())

    # Save article-to-cluster assignments
output_path = (
    PROJECT_ROOT / "data" / "processed"
    / "bnad_clustered.parquet"
)

clustering_data.drop(
    columns=["article_text"]
).to_parquet(output_path, index=False)

print("\nClustered dataset saved to:", output_path)
