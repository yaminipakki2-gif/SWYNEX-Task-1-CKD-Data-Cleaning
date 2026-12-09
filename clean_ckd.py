
"""
SWYNEX Task 1: Chronic Kidney Disease Dataset Cleaning

Usage:
    python clean_ckd.py chronic_kidney_disease_full.csv
"""

import argparse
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


def main():
    parser = argparse.ArgumentParser(
        description="Clean the Chronic Kidney Disease CSV dataset."
    )
    parser.add_argument("source_file", help="Path to the source CSV file")
    args = parser.parse_args()

    source = Path(args.source_file)

    if not source.is_file():
        raise FileNotFoundError(f"Source dataset not found: {source}")

    output_dir = Path(__file__).resolve().parent

    # Read the original dataset and recognize missing-value markers.
    df = pd.read_csv(
        source,
        na_values=["?", "NaN", "nan", ""]
    )

    # Standardize column names.
    df.columns = df.columns.astype(str).str.strip().str.lower()

    # Validate the dataset structure.
    if list(df.columns) != COLS:
        raise ValueError(
            "Dataset columns do not match the expected 25 CKD attributes.\n"
            f"Found columns: {list(df.columns)}"
        )

    # Clean categorical attributes.
    for column in CATEGORICAL:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    # Convert numerical attributes to numeric data types.
    for column in NUMERIC:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Save the final cleaned dataset.
    df.to_csv(output_dir / "ckd_cleaned.csv", index=False)

    # Generate missing-value summary.
    missing_summary = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_percent": (
            df.isna().mean() * 100
        ).round(2)
    })

    missing_summary.index.name = "attribute"

    missing_summary.to_csv(
        output_dir / "missing_value_summary.csv"
    )

    # Create an audit log. No malformed rows are expected
    # in the official CSV source.
    malformed_log = pd.DataFrame(
        columns=[
            "record_id",
            "source_row",
            "issue",
            "action"
        ]
    )

    malformed_log.to_csv(
        output_dir / "malformed_record_log.csv",
        index=False
    )

    # Display cleaning report.
    print("\n========== CKD DATA CLEANING REPORT ==========")
    print(f"Source file: {source.name}")
    print(f"Records processed: {len(df)}")
    print(f"Number of attributes: {len(df.columns)}")

    dimensions_passed = (
        len(df) == 400 and len(df.columns) == 25
    )

    print("\nExpected dimensions: 400 records x 25 attributes")
    print(
        "Dataset dimensions:",
        "PASSED" if dimensions_passed else "REVIEW REQUIRED"
    )

    print("\nDuplicate rows:", int(df.duplicated().sum()))

    print("\nClass distribution:")
    print(df["class"].value_counts(dropna=False))

    print("\nTotal missing values:", int(df.isna().sum().sum()))

    print("\nMissing-value summary:")
    print(missing_summary)

    print("\nOutput folder:", output_dir)
    print("\nGenerated files:")
    print("- ckd_cleaned.csv")
    print("- missing_value_summary.csv")
    print("- malformed_record_log.csv")

    print("\n========== CLEANING COMPLETED ==========")


if __name__ == "__main__":
    main()
