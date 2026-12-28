
from pathlib import Path
import pandas as pd
import pyarrow.parquet as pq

BASE = Path("data/raw")
OUTPUT = Path("eda_compact_report.txt")

report = []

def add(text=""):
    report.append(str(text))

def inspect_dataframe(name, df):
    add("\n" + "=" * 65)
    add(name)
    add("=" * 65)

    add(f"Shape: {df.shape}")

    add("\nColumns and data types:")
    for col in df.columns:
        add(f"{col}: {df[col].dtype}")

    add("\nMissing values (including empty strings):")
    missing = df.isna().sum()

    for col in df.select_dtypes(include=["object"]).columns:
        missing[col] += df[col].apply(
            lambda x: isinstance(x, str) and not x.strip()
        ).sum()

    add(missing.to_string())

    add("\nDuplicate rows:")
    add(df.duplicated().sum())

    add("\nSample values (first 2 rows, shortened):")
    for col in df.columns:
        values = df[col].head(2).astype(str).tolist()
        values = [v[:100] + "..." if len(v) > 100 else v
                  for v in values]
        add(f"{col}: {values}")

    add("\nPotential label distributions:")
    for col in df.columns:
        if any(word in col.lower() for word in
               ["label", "class", "category", "hate", "type"]):
            add(f"\n{col}:")
            add(df[col].value_counts(dropna=False).head(30).to_string())


# -------------------------------------------------
# 1. BD-SHS
# -------------------------------------------------

add("BD-SHS DATASET")

folder = BASE / "bd_shs"

for file in sorted(folder.glob("*.csv")):
    try:
        df = pd.read_csv(file)
        inspect_dataframe(file.name, df)
    except Exception as e:
        add(f"ERROR reading {file.name}: {e}")


# -------------------------------------------------
# 2. BD-FAKEDETECT
# -------------------------------------------------

add("\n\nBD-FAKEDETECT DATASET")

file = BASE / "bd_fakedetect" / "BD-FakeDetect.parquet"

if file.exists():
    try:
        parquet = pq.ParquetFile(file)

        add(f"Total rows: {parquet.metadata.num_rows}")
        add(f"Total columns: {parquet.metadata.num_columns}")
        add("\nParquet schema:")
        add(parquet.schema)

        # Read only the columns' metadata and a small sample
        df = pd.read_parquet(file)
        inspect_dataframe("BD-FakeDetect", df.head(100))

        add("\nFull-dataset label distributions:")
        for col in df.columns:
            if any(word in col.lower() for word in
                   ["label", "class", "decision", "verdict"]):
                add(f"\n{col}:")
                add(df[col].value_counts(dropna=False).to_string())

    except Exception as e:
        add(f"ERROR reading Parquet: {e}")


# -------------------------------------------------
# SAVE REPORT
# -------------------------------------------------

OUTPUT.write_text("\n".join(report), encoding="utf-8")

print("EDA report saved successfully!")
print("Location:", OUTPUT)
print("Report size:", round(OUTPUT.stat().st_size / 1024, 2), "KB")
