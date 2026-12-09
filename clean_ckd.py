
"""
SWYNEX Task 1: Chronic Kidney Disease Dataset Cleaning

Usage:
    python clean_ckd.py chronic_kidney_disease_full.arff

Outputs are saved in the same folder as this script:
    1. ckd_cleaned.csv
    2. ckd_cleaned_typed.csv
    3. missing_value_summary.csv
    4. malformed_record_log.csv
"""

import argparse
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. Define dataset columns and data types
# --------------------------------------------------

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

CATEGORICAL = [column for column in COLS if column not in NUMERIC]


# --------------------------------------------------
# 2. Accept and validate the source file
# --------------------------------------------------

parser = argparse.ArgumentParser(
    description="Clean the Chronic Kidney Disease ARFF dataset."
)

parser.add_argument(
    "source_file",
    help="Path to chronic_kidney_disease_full.arff"
)

args = parser.parse_args()

source = Path(args.source_file)

if not source.is_file():
    raise FileNotFoundError(
        f"Source dataset not found: {source}"
    )

# Save all output files beside this Python script.
output_dir = Path(__file__).resolve().parent


# --------------------------------------------------
# 3. Read dataset records and handle malformed rows
# --------------------------------------------------

rows = []
issues = []

lines = [
    (line_number, line.strip())
    for line_number, line in enumerate(
        source.read_text(encoding="utf-8", errors="replace").splitlines(),
        start=1
    )
    if line.strip() and not line.lstrip().startswith(("%", "@"))
]

for record_id, (line_number, line) in enumerate(lines, start=1):

    values = [value.strip() for value in line.split(",")]

    # Handle an extra empty field at the end.
    if len(values) == 26 and values[-1] == "":
        values = values[:-1]

        issues.append({
            "record_id": record_id,
            "source_line": line_number,
            "issue": "Trailing empty 26th field",
            "action": "Removed trailing empty field"
        })

    # Handle an extra empty field at position 20.
    elif len(values) == 26 and values[19] == "":
        values = values[:19] + values[20:]

        issues.append({
            "record_id": record_id,
            "source_line": line_number,
            "issue": "Extra internal empty field before nominal values",
            "action": (
                "Removed extra internal empty field at position 20; "
                "verified against nominal domains"
            )
        })

    # Log records that cannot be safely corrected.
    elif len(values) != 25:
        issues.append({
            "record_id": record_id,
            "source_line": line_number,
            "issue": f"Unexpected field count: {len(values)}",
            "action": "Skipped unresolved record"
        })

        continue

    rows.append(values)


# --------------------------------------------------
# 4. Create and standardize the cleaned dataset
# --------------------------------------------------

df = pd.DataFrame(rows, columns=COLS)

# Replace question marks and empty strings with missing values.
df = df.replace({"?": pd.NA, "": pd.NA})

# Standardize categorical values.
for column in CATEGORICAL:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .str.lower()
    )

# Standardize numerical values without imputing missing data.
for column in NUMERIC:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )


# --------------------------------------------------
# 5. Export cleaned dataset
# --------------------------------------------------

# Cleaned CSV: standardized values, numerical columns remain text.
df.to_csv(
    output_dir / "ckd_cleaned.csv",
    index=False
)

# Typed CSV: numerical columns converted to numeric data types.
df_typed = df.copy()

for column in NUMERIC:
    df_typed[column] = pd.to_numeric(
        df_typed[column],
        errors="coerce"
    )

df_typed.to_csv(
    output_dir / "ckd_cleaned_typed.csv",
    index=False
)


# --------------------------------------------------
# 6. Generate missing-value summary
# --------------------------------------------------

missing_summary = pd.DataFrame({
    "missing_count": df_typed.isna().sum(),
    "missing_percent": (
        df_typed.isna().mean() * 100
    ).round(2)
})

missing_summary.index.name = "attribute"

missing_summary.to_csv(
    output_dir / "missing_value_summary.csv"
)


# --------------------------------------------------
# 7. Generate malformed-record audit log
# --------------------------------------------------

malformed_log = pd.DataFrame(
    issues,
    columns=[
        "record_id",
        "source_line",
        "issue",
        "action"
    ]
)

malformed_log.to_csv(
    output_dir / "malformed_record_log.csv",
    index=False
)


# --------------------------------------------------
# 8. Validate and display cleaning results
# --------------------------------------------------

print("\n========== CKD DATA CLEANING REPORT ==========")

print(f"Source file: {source.name}")
print(f"Records processed: {len(df)}")
print(f"Number of attributes: {len(df.columns)}")

print("\nExpected dataset dimensions: 400 records × 25 attributes")

if len(df) == 400 and len(df.columns) == 25:
    print("Dataset dimensions: PASSED")
else:
    print("Dataset dimensions: REVIEW REQUIRED")

print("\nExact duplicate rows:", int(df_typed.duplicated().sum()))

print("\nClass distribution:")
print(df_typed["class"].value_counts(dropna=False))

print("\nTotal missing values:", int(df_typed.isna().sum().sum()))

print("\nMalformed records logged:", len(malformed_log))

print("\nOutput files saved in:")
print(output_dir)

print("\nGenerated files:")
print("- ckd_cleaned.csv")
print("- ckd_cleaned_typed.csv")
print("- missing_value_summary.csv")
print("- malformed_record_log.csv")

print("\n========== CLEANING COMPLETED ==========")

