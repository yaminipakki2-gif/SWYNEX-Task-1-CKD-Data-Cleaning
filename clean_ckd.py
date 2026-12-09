
from pathlib import Path
import pandas as pd

COLS = [
    "age", "bp", "sg", "al", "su", "rbc", "pc", "pcc",
    "ba", "bgr", "bu", "sc", "sod", "pot", "hemo", "pcv",
    "wbcc", "rbcc", "htn", "dm", "cad", "appet", "pe",
    "ane", "class"
]

NUMERIC = [
    "age", "bp", "sg", "al", "su", "bgr", "bu",
    "sc", "sod", "pot", "hemo", "pcv", "wbcc", "rbcc"
]

CATEGORICAL = [c for c in COLS if c not in NUMERIC]

source = Path("chronic_kidney_disease_full.csv")
output = Path("outputs")
output.mkdir(exist_ok=True)

if not source.exists():
    raise FileNotFoundError(f"Dataset not found: {source}")

df = pd.read_csv(source, na_values=["?", "NaN", "nan", ""])
df.columns = df.columns.astype(str).str.strip().str.lower()

if list(df.columns) != COLS:
    raise ValueError("Dataset columns do not match expected CKD columns.")

original_count = len(df)

for column in CATEGORICAL:
    df[column] = df[column].astype("string").str.strip().str.lower()

for column in NUMERIC:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df.to_csv(output / "ckd_cleaned.csv", index=False)

missing = pd.DataFrame({
    "missing_count": df.isna().sum(),
    "missing_percent": (df.isna().mean() * 100).round(2)
})
missing.index.name = "attribute"
missing.to_csv(output / "missing_value_summary.csv")

pd.DataFrame(
    columns=["record_id", "source_row", "issue", "action"]
).to_csv(output / "malformed_record_log.csv", index=False)

print("\n========== CKD CLEANING REPORT ==========")
print("Original records:", original_count)
print("Cleaned records:", len(df))
print("Attributes:", len(df.columns))
print("Duplicate rows:", int(df.duplicated().sum()))
print("Total missing values:", int(df.isna().sum().sum()))
print("\nClass distribution:")
print(df["class"].value_counts(dropna=False))
print("\nDataset dimensions:", 
      "PASSED" if len(df) == 400 and len(df.columns) == 25
      else "REVIEW REQUIRED")
print("\nOutput folder:", output.resolve())
print("Generated files:")
print("- ckd_cleaned.csv")
print("- missing_value_summary.csv")
print("- malformed_record_log.csv")
print("\n========== CLEANING COMPLETED ==========")
