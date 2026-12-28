
import pandas as pd
from pathlib import Path

BASE = Path("data/raw")

# =====================================================
# 1. BD-FAKEDETECT LABEL AUDIT
# =====================================================

print("\n" + "=" * 65)
print("BD-FAKEDETECT — LABEL AUDIT")
print("=" * 65)

fake = pd.read_parquet(
    BASE / "bd_fakedetect" / "BD-FakeDetect.parquet",
    columns=["title", "content/text", "label", "souce"]
)

# Preserve original labels and inspect normalized versions
fake["label_clean"] = fake["label"].astype("string").str.strip()
fake["label_normalized"] = fake["label_clean"].str.casefold()

print("\n1. Original labels (exact values):")
for label, count in fake["label"].value_counts(dropna=False).items():
    print(repr(label), ":", count)

print("\n2. Labels after trimming whitespace:")
print(fake["label_clean"].value_counts(dropna=False))

print("\n3. Labels after case normalization:")
print(fake["label_normalized"].value_counts(dropna=False))

print("\n4. Duplicate titles:")
duplicates = fake[fake["title"].duplicated(keep=False)]

print("Records involved:", len(duplicates))
print(
    duplicates[["title", "label", "souce"]]
    .sort_values("title")
    .head(20)
    .to_string(index=False)
)

print("\n5. Duplicate URLs:")
print(
    fake[fake["souce"].duplicated(keep=False)]
    [["souce", "title", "label"]]
    .head(15)
    .to_string(index=False)
)

print("\n6. Records with unusual labels:")
main_labels = ["false", "misleading", "altered", "scam", "satire", "true"]

unusual = fake[
    ~fake["label_normalized"].isin(main_labels)
]

print(
    unusual[["title", "label"]]
    .to_string(index=False)
)


# =====================================================
# 2. BNAD QUALITY AUDIT
# =====================================================

print("\n" + "=" * 65)
print("BNAD — ARTICLE QUALITY AUDIT")
print("=" * 65)

bnad = pd.read_json(
    BASE / "bnad" / "ekattorTv.jsonl",
    lines=True
)

# Preserve original time and convert to Bangladesh local time
bnad["Time_parsed"] = pd.to_datetime(
    bnad["Time"],
    errors="coerce",
    utc=True
).dt.tz_convert("Asia/Dhaka")

print("\n1. Exact duplicate rows:")
print(bnad.duplicated().sum())

print("\n2. Duplicate titles with different content:")
title_counts = bnad["Title"].value_counts()
repeated_titles = title_counts[title_counts > 1]

print("Repeated titles:", len(repeated_titles))

print("\nExamples:")
for title in repeated_titles.head(5).index:
    group = bnad[bnad["Title"] == title]

    print("\nTitle:", title)
    print("Records:", len(group))
    print("Unique contents:", group["Content"].nunique())
    print("Categories:", group["Category"].unique())

print("\n3. Monthly publication distribution:")
monthly = (
    bnad.dropna(subset=["Time_parsed"])
    .set_index("Time_parsed")
    .resample("MS")
    .size()
)

print(monthly.to_string())

print("\n4. Article length extremes:")
content_length = bnad["Content"].fillna("").str.len()

print("\nEmpty content:", (content_length == 0).sum())
print("\nShortest articles:")
print(
    bnad.loc[content_length.nsmallest(5).index,
             ["Title", "Content", "Category"]]
    .to_string(index=False)
)

print("\nLongest articles:")
print(
    bnad.loc[content_length.nlargest(5).index,
             ["Title", "Category"]]
    .to_string(index=False)
)

print("\nQUALITY AUDIT COMPLETED.")
