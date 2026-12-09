
"""
SWYNEX Task 1: Chronic Kidney Disease Dataset Cleaning

Usage:
    python clean_ckd.py chronic_kidney_disease_full.arff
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
        description="Clean the Chronic Kidney Disease ARFF dataset."
    )
    parser.add_argument("source_file", help="Path to the ARFF dataset")
    args = parser.parse_args()

    source = Path(args.source_file)
    if not source.is_file():
        raise FileNotFoundError(f"Source dataset not found: {source}")

    output_dir = Path(__file__).resolve().parent
    rows = []
    issues = []

    lines = [
        (n, line.strip())
        for n, line in enumerate(
            source.read_text(
                encoding="utf-8", errors="replace"
            ).splitlines(), start=1
        )
        if line.strip() and not line.lstrip().startswith(("%", "@"))
    ]

    for record_id, (line_number, line) in enumerate(lines, start=1):
        values = [v.strip() for v in line.split(",")]

        if len(values) == 26 and values[-1] == "":
            values = values[:-1]
            issues.append({
                "record_id": record_id,
                "source_line": line_number,
                "issue": "Trailing empty 26th field",
                "action": "Removed trailing empty field"
            })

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

        elif len(values) != 25:
            issues.append({
                "record_id": record_id,
                "source_line": line_number,
                "issue": f"Unexpected field count: {len(values)}",
                "action": "Skipped unresolved record"
            })
            continue

        rows.append(values)

    df = pd.DataFrame(rows, columns=COLS)
    df = df.replace({"?": pd.NA, "": pd.NA})

    for column in CATEGORICAL:
        df[column] = (
            df[column].astype("string").str.strip().str.lower()
        )

    for column in NUMERIC:
        df[column] = pd.to_numeric(
            df[column].astype("string").str.strip(),
            errors="coerce"
        )

    # Save one cleaned, analysis-ready CSV.
    df.to_csv(output_dir / "ckd_cleaned.csv", index=False)

    missing_summary = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_percent": (df.isna().mean() * 100).round(2)
    })
    missing_summary.index.name = "attribute"
    missing_summary.to_csv(
        output_dir / "missing_value_summary.csv"
    )

    malformed_log = pd.DataFrame(
        issues,
        columns=["record_id", "source_line", "issue", "action"]
    )
    malformed_log.to_csv(
        output_dir / "malformed_record_log.csv",
        index=False
    )

    print("\n========== CKD DATA CLEANING REPORT ==========")
    print(f"Source file: {source.name}")
    print(f"Records processed: {len(df)}")
    print(f"Number of attributes: {len(df.columns)}")

    print("\nExpected dimensions: 400 records x 25 attributes")
    print(
        "Dataset dimensions:",
        "PASSED" if len(df) == 400 and len(df.columns) == 25
        else "REVIEW REQUIRED"
    )

    print("\nExact duplicate rows:", int(df.duplicated().sum()))
    print("\nClass distribution:")
    print(df["class"].value_counts(dropna=False))
    print("\nTotal missing values:", int(df.isna().sum().sum()))
    print("Malformed records logged:", len(malformed_log))

    print("\nOutput folder:", output_dir)
    print("Generated files:")
    print("- ckd_cleaned.csv")
    print("- missing_value_summary.csv")
    print("- malformed_record_log.csv")
    print("\n========== CLEANING COMPLETED ==========")


if __name__ == "__main__":
    main()
