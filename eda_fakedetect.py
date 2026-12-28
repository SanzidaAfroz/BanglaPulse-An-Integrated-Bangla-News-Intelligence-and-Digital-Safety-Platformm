
import pandas as pd
from pathlib import Path

file = Path("data/raw/bd_fakedetect/BD-FakeDetect.parquet")

# Exclude binary image data
columns = [
    "souce",
    "title",
    "entry-date",
    "content/text",
    "context/investigation description",
    "claim_type",
    "final_decision",
    "Summary",
    "label"
]

df = pd.read_parquet(file, columns=columns)

print("=" * 65)
print("BD-FAKEDETECT — FULL DATASET EDA")
print("=" * 65)

print("\nShape:", df.shape)

print("\n1. LABEL DISTRIBUTION")
print(df["label"].value_counts(dropna=False))

print("\nLabel percentages:")
print(
    (df["label"].value_counts(normalize=True, dropna=False) * 100)
    .round(2)
)

print("\n2. CLAIM TYPE DISTRIBUTION")
print(df["claim_type"].value_counts(dropna=False))

print("\n3. MISSING VALUES")
print(df.isna().sum())

print("\n4. EMPTY STRINGS")
for col in df.select_dtypes(include="object").columns:
    count = df[col].fillna("").str.strip().eq("").sum()
    print(f"{col}: {count}")

print("\n5. DUPLICATES")
print("Exact duplicate rows:", df.duplicated().sum())
print("Duplicate titles:", df["title"].duplicated().sum())
print("Duplicate source URLs:", df["souce"].duplicated().sum())

print("\n6. TEXT LENGTH")
for col in ["title", "content/text", "Summary"]:
    lengths = df[col].fillna("").astype(str).str.len()

    print(f"\n{col}")
    print(lengths.describe().round(2))

print("\n7. LABEL AND CLAIM TYPE CROSS-TABULATION")
print(pd.crosstab(df["label"], df["claim_type"]))

print("\n8. SAMPLE LABELS")
for label in sorted(df["label"].dropna().unique()):
    print(f"\n{label}:")
    print(
        df.loc[df["label"] == label, "title"]
        .head(2)
        .to_string(index=False)
    )

print("\nEDA COMPLETED.")
