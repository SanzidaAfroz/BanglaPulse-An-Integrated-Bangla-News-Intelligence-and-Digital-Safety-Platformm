
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "bnad_clean.parquet"
)


def load_bnad_data():
    df = pd.read_parquet(DATA_PATH)
    return df


def prepare_article_text(df):
    data = df.copy()

    data["Title"] = data["Title"].fillna("").astype(str)
    data["Content"] = data["Content"].fillna("").astype(str)

    data["article_text"] = (
        data["Title"].str.strip()
        + " "
        + data["Content"].str.strip()
    ).str.strip()

    clustering_data = data[
        data["article_text"].str.len() > 0
    ].copy()

    return clustering_data


if __name__ == "__main__":
    df = load_bnad_data()
    clustering_data = prepare_article_text(df)

    print("Original records:", len(df))
    print("Records available for clustering:", len(clustering_data))
    print("Empty records excluded:", len(df) - len(clustering_data))

    print("\nSample prepared article:")
    print(clustering_data["article_text"].iloc[0][:500])
