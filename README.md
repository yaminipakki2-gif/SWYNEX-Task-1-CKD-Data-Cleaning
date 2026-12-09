# SWYNEX Task 1 – Chronic Kidney Disease Dataset Cleaning

## 1. Objective
Clean and inspect the Chronic Kidney Disease (CKD) dataset using Microsoft Excel and Python (Pandas). This project focuses on data quality, missing-value inspection, consistent formatting, and reproducible CSV outputs. It is a data-cleaning exercise, not a clinical diagnostic model.

## 2. Dataset Overview
- Source file: `chronic_kidney_disease_full.csv`
- Records processed: **400**
- Attributes: **25**
- Class distribution: **250 ckd**, **150 notckd**
- Total missing values: **1,012**
- Exact duplicate rows: **0**

## 3. Data-Cleaning Steps
1. Loaded the CSV dataset using Pandas.
2. Standardized column names by trimming whitespace and converting them to lowercase.
3. Replaced missing-value markers (`?`, blank strings, and recognized NaN values) with proper missing values.
4. Trimmed whitespace and standardized categorical values to lowercase.
5. Converted numerical attributes to numeric data types.
6. Checked for exact duplicate rows. No duplicates were found.
7. Preserved missing measurements rather than replacing them with arbitrary values.

## 4. Missing-Value Treatment
Missing values were retained in the cleaned dataset. No blanket mean or mode imputation was applied. The `missing_value_summary.csv` file reports missing counts and percentages for each attribute.

## 5. Python Workflow
The reproducible cleaning script is `clean_ckd.py`. It reads `chronic_kidney_disease_full.csv` from the same folder and saves outputs inside an `outputs` folder.

To run:

```bash
py -m pip install pandas
py clean_ckd.py
```

The script validates the expected 25 columns and prints a cleaning report.

## 6. Key Observations
- The dataset contains 400 records and 25 attributes.
- There are 1,012 missing values.
- Class distribution: 250 ckd and 150 notckd.
- No exact duplicate rows were identified.
- The CSV was structurally readable, so the malformed-record log is empty.

## 7. Deliverables
- `CKD_Cleaning_Workbook.xlsx` – Excel cleaning and analysis workbook.
- `clean_ckd.py` – reproducible Python cleaning script.
- `ckd_cleaned.csv` – final cleaned dataset.
- `missing_value_summary.csv` – missing-value report.
- `malformed_record_log.csv` – audit log; empty because no malformed records were identified.

## 8. Limitation and Integrity Note
Missing clinical measurements have been preserved, not recovered. The results documented here correspond to the CSV input and current Python script. Review the SWYNEX portal instructions before final submission.
