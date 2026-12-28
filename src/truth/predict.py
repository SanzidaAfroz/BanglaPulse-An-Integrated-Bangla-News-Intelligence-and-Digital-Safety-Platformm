
from pathlib import Path
import json
import joblib
import numpy as np


# Locate the main BanglaPulse project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "truth"
    / "banglatruth_logistic_regression.pkl"
)

CONFIG_PATH = (
    PROJECT_ROOT
    / "models"
    / "truth"
    / "banglatruth_config.json"
)


def load_artifacts():
    """Load the trained model and its configuration."""

    model = joblib.load(MODEL_PATH)

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        config = json.load(file)

    return model, config


def prepare_text(title="", content=""):
    """Combine title and article content."""

    title = str(title or "").strip()
    content = str(content or "").strip()

    return f"{title} {content}".strip()


def predict_record(title="", content=""):
    """Predict the dataset label for one Bangla news record."""

    text = prepare_text(title, content)

    if not text:
        raise ValueError("Please provide a title or article content.")

    model, config = load_artifacts()

    # Get class probabilities
    probabilities = model.predict_proba([text])[0]

    # Respect the model's actual class order
    classes = model.classes_

    # Retrieve thresholds from configuration
    thresholds = config["thresholds"]

    threshold_array = np.array([
        thresholds[cls] for cls in classes
    ])

    # Apply class-specific threshold adjustment
    adjusted_scores = probabilities / threshold_array

    predicted_label = classes[np.argmax(adjusted_scores)]

    # Return prediction and original probabilities
    return {
        "predicted_label": predicted_label,
        "probabilities": {
            cls: round(float(prob), 4)
            for cls, prob in zip(classes, probabilities)
        },
        "adjusted_scores": {
            cls: round(float(score), 4)
            for cls, score in zip(classes, adjusted_scores)
        },
        "requires_human_verification": True
    }
