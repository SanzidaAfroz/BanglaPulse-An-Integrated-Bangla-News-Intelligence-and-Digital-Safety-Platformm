# BanglaSafe — Baseline Experiment Summary

## Dataset
- Dataset: BD-SHS
- Training records after cleaning: 40,220
- Validation records: 5,028
- Test records: 5,029
- Task: Binary hate-speech classification

## Preprocessing decisions
- Removed exact duplicate training records.
- Removed two training sentences overlapping with the test set.
- Preserved the official validation and test sets.
- Retained replacement characters (`�`) in the initial baseline.

## Models compared
1. Character-level TF-IDF + Logistic Regression
2. Word-level TF-IDF + Logistic Regression
3. Combined character and word TF-IDF + Logistic Regression

The combined model achieved the best validation macro F1.

## Selected configuration
- Model: Combined Character + Word TF-IDF
- Classifier: Logistic Regression
- Decision threshold: 0.40

## Final test performance
- Accuracy: 89.18%
- Macro F1: 0.8918
- Hate precision: 0.8747
- Hate recall: 0.9044
- Hate F1: 0.8893

## Limitations
- Contextual and sarcastic language may be difficult to classify.
- Informal Bengali spelling and corrupted characters remain challenges.
- Dataset annotations may contain inconsistencies.
- Exact sentence overlap checks do not rule out near-duplicate or source-level leakage.

BanglaSafe demonstrates promising binary hate-speech classification performance. However, qualitative testing indicates limitations in detecting indirect and group-directed hostility. The model should therefore be treated as a preliminary screening system requiring human review.

## Intended use
BanglaSafe flags potentially harmful content for human review. Its predictions are not definitive judgments and should not automatically trigger censorship or punishment.