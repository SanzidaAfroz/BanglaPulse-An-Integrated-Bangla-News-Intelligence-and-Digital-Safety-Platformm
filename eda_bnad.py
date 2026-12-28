
import pandas as pd
from pathlib import Path

file = Path("data/raw/bnad/ekattorTv.jsonl")

# Read article data
df = pd.read_json(file, lines=True)

print("=" * 65)
print("BNAD — EKATTOR TV EDA")
print("=" * 65)

print("\nShape:", df.shape)

print("\n1. MISSING VALUES")
print(df.isna().sum())

print("\n2. EMPTY STRINGS")
for col in df.select_dtypes(include="object").columns:
    print(
        col,
        df[col].fillna("").str.strip().eq("").sum()
    )

print("\n3. DUPLICATES")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate titles:", df["Title"].duplicated().sum())

print("\n4. CATEGORY DISTRIBUTION")
print(df["Category"].value_counts().head(30))

print("\n5. TEXT LENGTH")
for col in ["Title", "Content"]:
    lengths = df[col].fillna("").astype(str).str.len()

    print(f"\n{col}")
    print(lengths.describe().round(2))

print("\n6. PUBLICATION DATE")
df["Time_parsed"] = pd.to_datetime(
    df["Time"],
    errors="coerce",
    utc=True
)

print(df["Time_parsed"].describe())
print("\nMissing/unparseable dates:", df["Time_parsed"].isna().sum())

print("\n7. SAMPLE RECORDS")
print(df[["Title", "Category", "Time"]].head(5).to_string(index=False))

print("\nEDA COMPLETED.")
