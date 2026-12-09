# SWYNEX Internship – Task 1: CKD Dataset Cleaning

## 1. Objective
Clean and inspect the UCI Chronic Kidney Disease dataset using both Microsoft Excel and Python (Pandas), documenting data-quality issues and reproducible decisions. This is a data-cleaning exercise, not a clinical diagnostic model.

## 2. Dataset overview
- Source file: `chronic_kidney_disease_full.arff` (UCI CKD dataset).
- Records retained: **400**; attributes: **25**.
- Class distribution: ckd: 250, notckd: 150.
- Missing values are represented by `?` in the source.

## 3. Data-quality inspection and actions
1. Parsed the ARFF data section and checked each record against the 25 declared attributes.
2. Found **3 malformed-length records**. Two had an extra trailing empty field, which was removed. One had an extra empty field at position 20; it was removed because the remaining nominal values then aligned with the declared domains (`htn`, `dm`, `cad`, `appet`, `pe`, `ane`, `class`). All three decisions are recorded in `malformed_record_log.csv`.
3. Replaced `?` and empty strings with true missing values (NA), not with zero.
4. Trimmed whitespace and standardized categorical text to lowercase.
5. Converted numeric attributes to numeric data types.
6. Checked exact duplicate rows: **0**. No rows were removed as duplicates.
7. Checked nominal fields against the values specified in the dataset description. Invalid values found: **0**.

## 4. Missing-value treatment
Missing values are retained as blanks/NA in the cleaned master dataset. No blanket mean/mode imputation was applied because it could distort distributions and relationships. For later modelling, imputation should be chosen separately using training data only, with the method documented per feature. See `missing_value_summary.csv` and the Excel `Missing_Summary` sheet.

## 5. Excel and Python workflow
**Excel:** imported the source data, checked column consistency, standardized whitespace/categorical labels, filtered missing markers, reviewed duplicates and malformed rows, and maintained summaries in the workbook.

**Python:** used Pandas to parse records, apply documented corrections, convert data types, calculate missingness, check duplicates and export reproducible CSV outputs. The script is `clean_ckd.py`.

To run the cleaning script:

```bash
python clean_ckd.py path/to/chronic_kidney_disease_full.arff
```
## 6. Key observations
- The source contains missing values across multiple clinical attributes; these must be handled transparently rather than silently replaced.
- The class distribution is not perfectly balanced (ckd: 250, notckd: 150).
- The malformed rows demonstrate why record-width checks and validation against attribute domains are important before analysis.


## 7. Deliverables

- `CKD_Cleaning_Workbook.xlsx` – cleaned data, standardized raw values, missingness, class distribution, malformed-record log and data dictionary.
- `ckd_cleaned.csv` and `ckd_cleaned_typed.csv` – cleaned CSV datasets.
- `malformed_record_log.csv` and `missing_value_summary.csv` – audit summaries.
- `clean_ckd.py` – reproducible Python cleaning script.

## 8. Limitation and integrity note
The cleaned file preserves missing values; it does not claim that missing clinical measurements have been recovered. The internal empty-field correction is based on alignment with the dataset's declared nominal categories and is explicitly logged for review. Please compare the deliverables with the exact SWYNEX portal instructions before submission.
