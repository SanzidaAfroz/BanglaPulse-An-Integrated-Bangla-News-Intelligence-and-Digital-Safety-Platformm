# BanglaTruth: Bangla Fake News Classification

## 1. Project Overview

BanglaTruth is the misinformation-classification component of the BanglaPulse project.

Its objective is to classify Bangla fact-checking records into three categories:

- **FALSE:** Claims labeled false in the source dataset.
- **MISLEADING:** Claims labeled misleading in the source dataset.
- **ALTERED:** Claims labeled altered in the source dataset.

The system uses machine learning and text features to predict the dataset's labels. It does not independently verify whether a claim is true or false.

## 2. Dataset Information

**Dataset:** BD-FakeDetect  
**Original file:** `data/raw/bd_fakedetect/BD-FakeDetect.parquet`  
**Original shape:** 5,929 records × 10 columns.

The original dataset contains the following columns:

- `souce`
- `title`
- `entry-date`
- `content/text`
- `context/investigation description`
- `claim_type`
- `final_decision`
- `Summary`
- `label`
- `image`

The original data was loaded using Pandas `read_parquet()`.

## 3. Exploratory Data Analysis and Cleaning

### 3.1 Label normalization

Labels were normalized using:

```python
bt["label_normalized"] = (
    bt["label"].astype(str).str.strip().str.upper()
)
```

This addressed formatting inconsistencies such as trailing spaces and differences in capitalization.

### 3.2 Duplicate removal

Three exact duplicate rows were removed.

Repeated titles were not automatically removed because different records can share a title while containing different information.

### 3.3 Unlabeled records

Four records had the literal label `"nan"`.

These records were excluded from supervised training.

### 3.4 Inconsistent source records

Four problematic records were excluded:

- Two Tripura-related records with conflicting labels for identical content.
- One local-election record whose content did not match its title.
- One Greece-related record whose content did not match its title.

### 3.5 Cleaning summary

| Stage | Records |
|---|---:|
| Original dataset | 5,929 |
| After exact duplicate removal | 5,926 |
| After excluding unlabeled records | 5,922 |
| After excluding problematic records | **5,918** |

### 3.6 Cleaned label distribution

| Label | Records |
|---|---:|
| FALSE | 4,401 |
| MISLEADING | 1,002 |
| ALTERED | 423 |
| SCAM | 66 |
| SATIRE | 15 |
| TRUE | 5 |
| UNKNOWN | 2 |
| HALF TRUE | 1 |
| HISTORY | 1 |
| MOSTLY FALSE | 1 |
| PARTLY FALSE | 1 |
| **Total** | **5,918** |

### 3.7 Three-class dataset

The initial classification task focuses on the three most represented categories:

| Class | Records | Percentage |
|---|---:|---:|
| FALSE | 4,401 | 75.54% |
| MISLEADING | 1,002 | 17.20% |
| ALTERED | 423 | 7.26% |
| **Total** | **5,826** | **100%** |

The remaining 92 records were retained in the cleaned dataset but excluded from this initial three-class task.

## 4. Feature Preparation

The model uses two text fields:

- `title`
- `content/text`

They were combined into a single text feature.

The following fields were excluded from model input:

- `context/investigation description`
- `final_decision`
- `Summary`
- `image`

These fields could reveal the fact-checking outcome and introduce target leakage.

The `souce` field was retained only for group-aware dataset splitting. It was not used as a model feature.

No empty text records remained after preparation.

**Prepared dataset:** 5,826 records.

## 5. Train, Validation and Test Splitting

A source-aware stratified splitting approach was used with `StratifiedGroupKFold`.

This helped ensure that records sharing the same source URL did not appear across different splits.

| Split | Records | Approximate proportion |
|---|---:|---:|
| Training | 4,160 | 71.4% |
| Validation | 833 | 14.3% |
| Test | 833 | 14.3% |
| **Total** | **5,826** | **100%** |

The class distributions were approximately consistent across the three splits.

Source URL overlap between train, validation and test splits was zero.

The test set remained untouched during model selection and threshold tuning.

## 6. Feature Extraction

We used TF-IDF (Term Frequency–Inverse Document Frequency) to convert text into numerical features.

Two types of text features were combined:

### Character-level TF-IDF

- Analyzer: `char`
- N-gram range: (2, 5)
- Minimum document frequency: 2
- Maximum features: 150,000
- Sublinear term frequency: enabled

Character-level features can capture parts of Bangla words, spelling variations and other textual patterns.

### Word-level TF-IDF

- Analyzer: `word`
- N-gram range: (1, 2)
- Minimum document frequency: 2
- Maximum features: 50,000
- Sublinear term frequency: enabled

Word-level features capture individual words and pairs of consecutive words.

Both feature representations were combined using Scikit-learn's `FeatureUnion`.

## 7. Model Experiments

We compared Logistic Regression and Linear Support Vector Machine (Linear SVM).

Class weighting was used to account for the imbalance between the three categories.

### 7.1 Standard Logistic Regression

Configuration:

- Combined character and word TF-IDF.
- Logistic Regression.
- `class_weight="balanced"`.
- `max_iter=1000`.

Validation results:

| Metric | Score |
|---|---:|
| Accuracy | 0.7599 |
| Macro F1 | 0.6483 |

### 7.2 Linear SVM

Configuration:

- Same combined TF-IDF representation.
- LinearSVC.
- `class_weight="balanced"`.
- Initial C = 1.0.

Validation results:

| Metric | Score |
|---|---:|
| Accuracy | 0.8055 |
| Macro F1 | 0.6487 |

### 7.3 Weighted Logistic Regression

A separate experiment used manually specified class weights:

```python
class_weight={
    "FALSE": 1,
    "MISLEADING": 2,
    "ALTERED": 2.5
}
```

Validation results:

| Metric | Score |
|---|---:|
| Accuracy | 0.8043 |
| Macro F1 | 0.6252 |

This experiment did not improve macro F1 and was not selected.

## 8. Logistic Regression Threshold Tuning

The standard Logistic Regression model used its default class prediction behavior.

We experimented with class-specific probability thresholds using validation probabilities.

The selected thresholds were:

| Class | Threshold |
|---|---:|
| FALSE | 0.50 |
| MISLEADING | 0.60 |
| ALTERED | 0.50 |

The adjusted scores were calculated by dividing each class probability by its corresponding threshold before selecting the highest-scoring class.

Validation results:

| Metric | Score |
|---|---:|
| Accuracy | 0.7719 |
| Macro F1 | 0.6523 |

The threshold-tuned model improved macro F1 slightly compared with standard Logistic Regression.

## 9. Linear SVM Hyperparameter Tuning

We tested five C values:

| C | Accuracy | Macro F1 |
|---:|---:|---:|
| 0.1 | 0.7983 | 0.6298 |
| 0.5 | 0.8091 | **0.6529** |
| 1.0 | 0.8055 | 0.6487 |
| 2.0 | 0.8031 | 0.6366 |
| 5.0 | 0.8007 | 0.6394 |

The best SVM configuration was C = 0.5.

## 10. Model Comparison

| Model | Validation Accuracy | Validation Macro F1 |
|---|---:|---:|
| Standard Logistic Regression | 0.7599 | 0.6483 |
| Threshold-tuned Logistic Regression | 0.7719 | 0.6523 |
| Linear SVM (C = 0.5) | **0.8091** | **0.6529** |

Although SVM achieved slightly higher macro F1 and substantially higher accuracy, its recall for the minority classes was lower.

### Class-wise comparison

| Model | Class | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Tuned LR | FALSE | 0.8609 | 0.8362 | 0.8484 |
| Tuned LR | MISLEADING | 0.5507 | 0.5278 | 0.5390 |
| Tuned LR | ALTERED | 0.4881 | 0.6833 | 0.5694 |
| SVM | FALSE | 0.8420 | 0.9237 | 0.8810 |
| SVM | MISLEADING | 0.6346 | 0.4583 | 0.5323 |
| SVM | ALTERED | 0.6923 | 0.4500 | 0.5455 |

The threshold-tuned Logistic Regression identified more MISLEADING and ALTERED records.

For the project's misinformation-detection objective, minority-class recall was considered important.

Therefore, threshold-tuned Logistic Regression was selected as the provisional final model.

## 11. Final Test Evaluation

The selected model was evaluated on the untouched test set of 833 records.

### Overall results

| Metric | Test Score |
|---|---:|
| Accuracy | **0.7515** |
| Macro F1 | **0.6205** |
| Weighted F1 | 0.75 |

### Classification report

| Class | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| FALSE | 0.84 | 0.83 | 0.84 | 629 |
| MISLEADING | 0.46 | 0.41 | 0.44 | 143 |
| ALTERED | 0.51 | 0.69 | 0.59 | 61 |

### Confusion matrix

Rows represent actual labels and columns represent predicted labels.

| Actual / Predicted | FALSE | MISLEADING | ALTERED |
|---|---:|---:|---:|
| FALSE | 525 | 68 | 36 |
| MISLEADING | 80 | 59 | 4 |
| ALTERED | 18 | 1 | 42 |

### Interpretation

- FALSE is the strongest-performing class.
- MISLEADING is the weakest-performing class.
- ALTERED has relatively good recall but modest precision.
- The difference between validation macro F1 (0.6523) and test macro F1 (0.6205) indicates weaker performance on unseen source groups.

These limitations must be acknowledged in the project report.

## 12. Saved Model and Configuration

The selected model and its configuration were saved.

### Model

`models/truth/banglatruth_logistic_regression.pkl`

### Configuration

`models/truth/banglatruth_config.json`

The configuration stores:

- Model name and feature extraction approach.
- Class names.
- Class-specific thresholds.
- Validation metrics.
- Test metrics.

**Important:** The saved Logistic Regression estimator does not automatically apply the class-specific thresholds through its normal `predict()` method. The prediction pipeline must load the configuration and apply the thresholds explicitly.

## 13. Limitations and Future Improvements

### Current limitations

1. The dataset is highly imbalanced.
2. MISLEADING and ALTERED have comparatively limited training examples.
3. The model can confuse FALSE and MISLEADING.
4. Test performance is lower than validation performance.
5. Source-aware splitting does not guarantee independence across topics, events, authors or near-duplicate claims.
6. The model learns patterns from the source dataset's labels and does not independently verify claims.

### Potential future improvements

- Investigate additional Bangla misinformation datasets.
- Improve minority-class representation.
- Examine difficult MISLEADING and ALTERED examples.
- Explore Bangla-specific pretrained transformer models.
- Evaluate robustness on independent external datasets.
- Develop explainability features.
- Integrate human verification into the application workflow.

## 14. Conclusion

BanglaTruth currently uses a combined character- and word-level TF-IDF representation with threshold-tuned Logistic Regression.

The final test macro F1 is 0.6205, with accuracy of 0.7515.

The model is suitable as an initial research prototype and decision-support component within BanglaPulse. It should not be presented as an autonomous fact-checking system.

All predictions should be treated as preliminary classifications requiring independent verification.

---

**Technology used:** Python, Pandas, NumPy, Scikit-learn, TF-IDF, Logistic Regression, Linear SVM, PyArrow and Joblib.