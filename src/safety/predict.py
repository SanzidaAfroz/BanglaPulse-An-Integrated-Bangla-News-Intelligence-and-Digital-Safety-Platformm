
from pathlib import Path
import json
import joblib

PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    PROJECT_ROOT / "models" / "safety"
    / "bangasafe_combined_tfidf.pkl"
)

CONFIG_PATH = (
    PROJECT_ROOT / "models" / "safety"
    / "bangasafe_config.json"
)


def load_artifacts():
    model = joblib.load(MODEL_PATH)

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        config = json.load(file)

    return model, config


def prepare_text(text=""):
    return str(text or "").strip()


def predict_record(text=""):

    text = prepare_text(text)

    if not text:
        raise ValueError("Please enter some Bangla text.")

    model, config = load_artifacts()

    probabilities = model.predict_proba([text])[0]

    classes = model.classes_

    positive_class = config["positive_class"]
    threshold = config["threshold"]

    probability_map = {
        int(cls): float(prob)
        for cls, prob in zip(classes, probabilities)
    }

    hate_probability = probability_map[positive_class]

    predicted_label = (
        "HATE"
        if hate_probability >= threshold
        else "NON-HATE"
    )

    return {
        "predicted_label": predicted_label,

        "probabilities": {
            "NON-HATE": round(
                probability_map[config["negative_class"]], 4
            ),
            "HATE": round(hate_probability, 4)
        },

        "threshold": threshold,

        "requires_human_review": True
    }
