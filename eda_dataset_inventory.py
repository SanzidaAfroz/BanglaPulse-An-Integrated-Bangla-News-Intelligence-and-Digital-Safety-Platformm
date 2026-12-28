
from pathlib import Path
import pandas as pd
import pyarrow.parquet as pq
import json

# =====================================================
# BANG L A P U L S E — DATASET INVENTORY
# =====================================================

BASE = Path("data/raw")

def show_dataframe_info(name, df):
    print("\n" + "=" * 75)
    print(f"DATASET: {name}")
    print("=" * 75)

    print("\nShape:", df.shape)

    print("\nColumns:")
    for col in df.columns:
        print(f"  - {col}")

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.any() else "No missing values in sample")

    print("\nSample records:")
    print(df.head(3).to_string())


# =====================================================
# 1. BD-SHS — HATE SPEECH DATASET
# =====================================================

print("\n\n### 1. BD-SHS ###")

shs_folder = BASE / "bd_shs"

if shs_folder.exists():
    csv_files = list(shs_folder.glob("*.csv"))

    if not csv_files:
        print("No CSV files found in:", shs_folder)

    for file in csv_files:
        try:
            df = pd.read_csv(file)
            show_dataframe_info(file.name, df)
        except Exception as e:
            print(f"Error reading {file.name}: {e}")
else:
    print("Folder not found:", shs_folder)


# =====================================================
# 2. BD-FAKEDETECT — MISINFORMATION DATASET
# =====================================================

print("\n\n### 2. BD-FAKEDETECT ###")

fake_file = BASE / "bd_fakedetect" / "BD-FakeDetect.parquet"

if fake_file.exists():
    try:
        parquet_file = pq.ParquetFile(fake_file)

        print("\nTotal rows:", parquet_file.metadata.num_rows)
        print("Total columns:", parquet_file.metadata.num_columns)
        print("\nSchema:")
        print(parquet_file.schema)

        # Read only a small sample first
        batch = next(parquet_file.iter_batches(batch_size=5))
        df_sample = batch.to_pandas()

        show_dataframe_info("BD-FakeDetect sample", df_sample)

    except Exception as e:
        print("Error reading Parquet:", e)
else:
    print("File not found:", fake_file)


# =====================================================
# 3. BNAD — BANGLA NEWS ARTICLE DATASET
# =====================================================

print("\n\n### 3. BNAD ###")

bnad_folder = BASE / "bnad"

if bnad_folder.exists():

    # Inspect category.txt
    category_file = bnad_folder / "category.txt"

    if category_file.exists():
        print("\nCategory file:")
        print(category_file.read_text(encoding="utf-8")[:3000])

    jsonl_files = list(bnad_folder.glob("*.jsonl"))

    if not jsonl_files:
        print("No JSONL files found.")

    for file in jsonl_files:
        print("\n" + "-" * 65)
        print("File:", file.name)
        print("Size (MB):", round(file.stat().st_size / (1024 * 1024), 2))

        try:
            # Read only the first 5 records
            df = pd.read_json(
                file,
                lines=True,
                nrows=5
            )

            show_dataframe_info(file.name, df)

        except Exception as e:
            print(f"Error reading {file.name}: {e}")

else:
    print("Folder not found:", bnad_folder)


print("\n\nDATASET INVENTORY COMPLETED.")
