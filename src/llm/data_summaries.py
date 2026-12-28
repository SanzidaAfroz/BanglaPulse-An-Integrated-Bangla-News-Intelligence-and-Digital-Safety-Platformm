
from pathlib import Path
import json

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]

TRENDS_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "bnad_clustered.parquet"
)

TRUTH_CONFIG_PATH = (
    PROJECT_ROOT / "models" / "truth" / "banglatruth_config.json"
)

SAFETY_CONFIG_PATH = (
    PROJECT_ROOT / "models" / "safety" / "bangasafe_config.json"
)


def load_json(path):
    if not path.exists():
        raise FileNotFoundError(f"Configuration not found: {path}")

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_news_trends_summary():
    if not TRENDS_DATA_PATH.exists():
        raise FileNotFoundError(
            f"News trends dataset not found: {TRENDS_DATA_PATH}"
        )

    df = pd.read_parquet(TRENDS_DATA_PATH)

    if df.empty:
        raise ValueError("The news trends dataset is empty.")

    summary = {
        "total_articles": int(len(df))
    }

    if "Parsed_Time" in df.columns:
        dates = pd.to_datetime(
            df["Parsed_Time"],
            errors="coerce"
        ).dropna()

        # Remove timezone before monthly aggregation.
        if dates.dt.tz is not None:
            dates = dates.dt.tz_localize(None)

        summary["articles_with_valid_dates"] = int(len(dates))
        summary["articles_without_valid_dates"] = int(
            len(df) - len(dates)
        )

        if not dates.empty:
            summary["date_range"] = {
                "start": str(dates.min().date()),
                "end": str(dates.max().date())
            }

            monthly_counts = (
                dates.dt.to_period("M")
                .value_counts()
                .sort_index()
            )

            summary["recent_monthly_publications"] = {
                str(month): int(count)
                for month, count in monthly_counts.tail(12).items()
            }

    if "Broad_Category" in df.columns:
        category_counts = df["Broad_Category"].dropna().value_counts()

        summary["top_categories"] = {
            str(category): int(count)
            for category, count in category_counts.head(5).items()
        }

        summary["total_categories"] = int(
            df["Broad_Category"].nunique()
        )

    if "Cluster" in df.columns:
        cluster_counts = df["Cluster"].dropna().value_counts()

        summary["total_clusters"] = int(
            df["Cluster"].nunique()
        )

        summary["cluster_distribution"] = {
            str(cluster): int(count)
            for cluster, count in cluster_counts.head(5).items()
        }

    return summary


def get_banglatruth_summary():
    config = load_json(TRUTH_CONFIG_PATH)

    return {
        "model_name": config["model_name"],
        "feature_extraction": config["feature_extraction"],
        "classifier": config["classifier"],
        "classes": config["classes"],
        "decision_thresholds": config["thresholds"],
        "validation_metrics": config["validation"],
        "test_metrics": config["test"],
        "interpretation": (
            "Predictions are model classifications, "
            "not independently verified facts."
        )
    }


def get_banglasafe_summary():
    config = load_json(SAFETY_CONFIG_PATH)

    return {
        "model_name": config["model_name"],
        "model_type": config["model_type"],
        "decision_threshold": config["threshold"],
        "validation_metrics": config["validation"],
        "test_metrics": config["test"],
        "interpretation": (
            "Predictions indicate potentially harmful content "
            "and should support human review, not automatic "
            "moderation decisions."
        )
    }



def get_banglasafe_summary():
    config = load_json(SAFETY_CONFIG_PATH)

    return {
        "model_name": config["model_name"],
        "model_type": config["model_type"],
        "decision_threshold": config["threshold"],
        "validation_metrics": config["validation"],
        "test_metrics": config["test"],
        "confusion_matrix_interpretation": {
            "matrix": config["test"]["confusion_matrix"],
            "class_order": ["NON-HATE", "HATE"],
            "rows": "Actual labels",
            "columns": "Predicted labels",
            "true_non_hate": 2300,
            "false_hate": 313,
            "missed_hate": 231,
            "true_hate": 2185,
            "actual_non_hate_total": 2613,
            "actual_hate_total": 2416,
            "total_samples": 5029
        },
        "interpretation": (
            "Predictions indicate potentially harmful content "
            "and should support human review, not automatic "
            "moderation decisions."
        )
    }
