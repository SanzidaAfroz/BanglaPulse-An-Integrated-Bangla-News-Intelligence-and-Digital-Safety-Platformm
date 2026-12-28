
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path("data/raw")
OUT = Path("reports/figures")
OUT.mkdir(parents=True, exist_ok=True)

def save_plot(filename):
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=200, bbox_inches="tight")
    plt.close()
    print("Saved:", filename)


# =====================================================
# 1. BD-SHS
# =====================================================

shs_folder = BASE / "bd_shs"

shs = pd.concat(
    [pd.read_csv(shs_folder / name)
     for name in ["train.csv", "val.csv", "test.csv"]],
    ignore_index=True
)

# Binary label distribution
shs["hate speech"].value_counts().sort_index().plot(
    kind="bar",
    rot=0
)
plt.title("BD-SHS: Hate Speech Distribution")
plt.xlabel("Class (0 = Non-hate, 1 = Hate)")
plt.ylabel("Number of comments")
save_plot("bdshs_class_distribution.png")

# Detailed hate speech types
hate_types = (
    shs.loc[shs["hate speech"] == 1, "type"]
    .dropna()
    .value_counts()
    .head(15)
)

hate_types.sort_values().plot(kind="barh", figsize=(9, 6))
plt.title("BD-SHS: Top Hate Speech Types")
plt.xlabel("Number of comments")
plt.ylabel("Annotation type")
save_plot("bdshs_hate_types.png")


# =====================================================
# 2. BD-FAKEDETECT
# =====================================================

fake = pd.read_parquet(
    BASE / "bd_fakedetect" / "BD-FakeDetect.parquet",
    columns=[
        "title", "content/text",
        "claim_type", "label"
    ]
)

# Normalize only formatting, not label meaning
fake["label_clean"] = (
    fake["label"].astype("string").str.strip().str.upper()
)

fake["label_clean"].value_counts(dropna=False).plot(
    kind="bar",
    figsize=(10, 5)
)
plt.title("BD-FakeDetect: Original Label Distribution")
plt.xlabel("Label")
plt.ylabel("Number of records")
plt.xticks(rotation=45, ha="right")
save_plot("fake_label_distribution.png")

# Claim type distribution
fake["claim_type"].value_counts().plot(
    kind="bar",
    figsize=(9, 5)
)
plt.title("BD-FakeDetect: Claim Type Distribution")
plt.xlabel("Claim type")
plt.ylabel("Number of records")
plt.xticks(rotation=40, ha="right")
save_plot("fake_claim_types.png")

# Text length distributions
fake["title_length"] = fake["title"].fillna("").str.len()
fake["content_length"] = fake["content/text"].fillna("").str.len()

plt.hist(fake["title_length"], bins=30)
plt.title("BD-FakeDetect: Title Length Distribution")
plt.xlabel("Characters")
plt.ylabel("Number of records")
save_plot("fake_title_length.png")

plt.hist(fake["content_length"], bins=40)
plt.title("BD-FakeDetect: Content Length Distribution")
plt.xlabel("Characters")
plt.ylabel("Number of records")
save_plot("fake_content_length.png")


# =====================================================
# 3. BNAD
# =====================================================

bnad = pd.read_json(
    BASE / "bnad" / "ekattorTv.jsonl",
    lines=True
)

# Category distribution
bnad["Category"].value_counts().head(15).sort_values().plot(
    kind="barh",
    figsize=(9, 6)
)
plt.title("BNAD: Top 15 News Categories")
plt.xlabel("Number of articles")
plt.ylabel("Category")
save_plot("bnad_categories.png")

# Monthly publication trends
bnad["Time_parsed"] = pd.to_datetime(
    bnad["Time"],
    errors="coerce",
    utc=True
).dt.tz_convert("Asia/Dhaka")

monthly = (
    bnad.dropna(subset=["Time_parsed"])
    .set_index("Time_parsed")
    .resample("MS")
    .size()
)

monthly.plot(figsize=(12, 5))
plt.title("BNAD: Monthly News Publication Volume")
plt.xlabel("Month")
plt.ylabel("Number of articles")
save_plot("bnad_monthly_trends.png")

# Article length
bnad["content_length"] = bnad["Content"].fillna("").str.len()

plt.hist(bnad["content_length"], bins=50)
plt.title("BNAD: Article Content Length Distribution")
plt.xlabel("Characters")
plt.ylabel("Number of articles")
save_plot("bnad_content_length.png")


print("\nAll EDA visualizations generated!")
print("Output folder:", OUT)
