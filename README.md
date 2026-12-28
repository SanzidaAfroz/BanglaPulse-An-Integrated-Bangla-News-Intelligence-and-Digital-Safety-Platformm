# 🇧🇩 BanglaPulse
### AI-Powered Bangla News & Digital Intelligence Platform

BanglaPulse is an integrated machine-learning platform designed to analyze Bangla news trends, screen potentially misleading information, identify potentially harmful online content, and generate AI-assisted analytical insights.

The platform combines traditional machine-learning techniques with a generative AI interpretation layer to support the analysis of Bangla digital content.

---

## 🌟 Key Features

### 1. News Trends
- Explore Bangla news categories and publication patterns.
- Analyze news articles using machine-learning clustering.
- Discover groups of similar news articles.
- Visualize publication statistics and category distributions.

### 2. BanglaTruth — Misinformation Screening
- Classifies Bangla news content into three categories:
  - FALSE
  - MISLEADING
  - ALTERED
- Uses combined character-level and word-level TF-IDF features.
- Uses Logistic Regression with class weighting and validation-based threshold tuning.
- Supports individual text analysis and batch CSV prediction.

**Important:** Predictions are preliminary model classifications, not independently verified facts.

### 3. BanglaSafe — Hate Speech Detection
- Identifies potentially hateful Bangla text.
- Classifies content into:
  - HATE
  - NON-HATE
- Uses combined character-level and word-level TF-IDF features.
- Uses Logistic Regression with a validation-selected decision threshold.
- Supports individual text analysis and batch CSV prediction.

Predictions are intended to support human review, not automatic moderation or punishment.

### 4. AI Insights
- Integrates Google Gemini API.
- Analyzes structured statistics from News Trends, BanglaTruth, and BanglaSafe.
- Generates analytical reports covering:
  - Overall overview
  - Important findings
  - Potential concerns
  - Recommendations
  - Limitations
- Allows users to download reports in Markdown format.

Gemini acts as an interpretation layer. The underlying machine-learning models independently generate their predictions.

---

## 🛠️ Technology Stack

| Area | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Text Representation | TF-IDF |
| Classification | Logistic Regression |
| Clustering | K-Means |
| Visualization | Plotly |
| Web Application | Streamlit |
| Model Persistence | Joblib |
| Dataset Storage | Parquet, CSV, JSONL |
| Generative AI | Google Gemini API |

---

## 📊 Datasets

BanglaPulse uses three separate datasets for its analytical modules.

### BNAD — Bangla News Articles Dataset
Used for News Trends analysis, category exploration, and clustering.

- Original collection: 67,392 articles.
- Records after exact duplicate removal: 58,309.
- Covers March 2021 to March 2024.
- Includes article titles, categories, publication dates, content, and tags.

### BD-FakeDetect
Used for BanglaTruth misinformation screening.

- Original records: 5,929.
- Cleaned records: 5,918.
- Three-class modeling records: 5,826.
- Classes: FALSE, MISLEADING, ALTERED.

### BD-SHS
Used for BanglaSafe hate-speech classification.

- Training records: 40,224 originally.
- Validation records: 5,028.
- Test records: 5,029.
- Binary classification: HATE and NON-HATE.

**Dataset note:** Raw datasets are not included in this repository. Users must obtain them from their respective sources and follow the applicable dataset licenses and usage conditions.

---

## 📈 Model Evaluation

The following results are from the held-out test sets.

### BanglaTruth

| Metric | Result |
|---|---:|
| Accuracy | 75.15% |
| Macro F1-score | 0.6205 |

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| FALSE | 0.84 | 0.83 | 0.84 |
| MISLEADING | 0.46 | 0.41 | 0.44 |
| ALTERED | 0.51 | 0.69 | 0.59 |

The model performs better on FALSE content than on MISLEADING and ALTERED content. This highlights the difficulty of distinguishing nuanced misinformation using traditional text-based features.

### BanglaSafe

| Metric | Result |
|---|---:|
| Accuracy | 89.18% |
| Macro F1-score | 0.8918 |
| Weighted F1-score | 0.8919 |

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| NON-HATE | 0.9087 | 0.8802 | 0.8942 |
| HATE | 0.8747 | 0.9044 | 0.8893 |

The model demonstrates relatively balanced performance across both classes, although false positives and false negatives remain.

**Evaluation note:** These results represent performance on the available held-out datasets. They do not guarantee performance on every real-world Bangla text.

---

## 🏗️ Project Architecture

```text
BanglaPulse/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── config/
│
├── data/
│   ├── raw/
│   │   ├── bd_shs/
│   │   ├── bd_fakedetect/
│   │   └── bnad/
│   ├── interim/
│   └── processed/
│
├── notebooks/
│   ├── 01_bd_shs_eda.ipynb
│   ├── 02_bd_fakedetect_eda.ipynb
│   ├── 03_bnad_eda.ipynb
│   ├── 04_combined_dataset_insights.ipynb
│   └── 05_banglatruth_preprocessing.ipynb
│
├── src/
│   ├── preprocessing/
│   ├── trends/
│   ├── truth/
│   ├── safety/
│   ├── llm/
│   └── visualization/
│
├── models/
│   ├── trends/
│   ├── truth/
│   └── safety/
│
├── tests/
│
└── screenshots/
```

Each analytical module maintains its own preprocessing and modeling pipeline. Their structured outputs are combined at the application and AI Insights layers.

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd BanglaPulse
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare the datasets

Place the required datasets in their corresponding directories under `data/raw/`.

The processed datasets and model artifacts must also be available in the paths expected by the application.

### 5. Configure the Gemini API

Create the following directory and file:

```text
.streamlit/
    secrets.toml
```

Add your Gemini API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never commit your API key or `secrets.toml` to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The BanglaPulse application should open in your browser.

---

## 🖥️ Application Modules

The Streamlit application provides a unified interface with five navigation pages:

1. Overview
2. News Trends
3. BanglaTruth
4. BanglaSafe
5. AI Insights

Users can explore analytical results, submit individual Bangla text, upload CSV files for batch analysis, and generate downloadable AI-assisted reports.

---

## ⚠️ Limitations and Responsible Use

- News publication frequency reflects the available dataset, not necessarily real-world public interest or event frequency.
- News clustering identifies textual similarity, not verified event relationships.
- BanglaTruth predictions do not establish the factual accuracy of a claim.
- BanglaSafe predictions are indicators for human review, not definitive judgments of harmful intent.
- The models may produce false positives and false negatives.
- Gemini-generated reports may contain interpretation errors and should be reviewed.
- Dataset coverage, class imbalance, annotation quality, and domain shifts may affect model performance.

BanglaPulse is designed as an analytical and decision-support platform, not an autonomous fact-checking or content-moderation system.

---

## 🚀 Future Improvements

Potential future directions include:

- Improving minority-class performance in BanglaTruth.
- Expanding Bangla misinformation datasets.
- Exploring transformer-based Bangla language models.
- Improving contextual and implicit hate-speech detection.
- Adding explainability techniques for model predictions.
- Developing more detailed news-cluster interpretation.
- Expanding temporal and cross-category trend analysis.

---

## 👩‍💻 Project

**BanglaPulse — AI-Powered Bangla News & Digital Intelligence Platform**

Built with Python, Machine Learning, Streamlit, and Google Gemini.

**Project Status:** Core application modules operational.

---

*BanglaPulse aims to make Bangla digital content analysis more accessible through machine learning and AI-assisted interpretation.*