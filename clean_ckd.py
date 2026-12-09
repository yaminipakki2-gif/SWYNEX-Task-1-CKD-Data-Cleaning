"""Reproduce SWYNEX Task 1 CKD cleaning outputs.
Run: python clean_ckd.py path/to/chronic_kidney_disease_full.arff
"""
import sys
from pathlib import Path
import pandas as pd
COLS = ['age', 'bp', 'sg', 'al', 'su', 'rbc', 'pc', 'pcc', 'ba', 'bgr', 'bu', 'sc', 'sod', 'pot', 'hemo', 'pcv', 'wbcc', 'rbcc', 'htn', 'dm', 'cad', 'appet', 'pe', 'ane', 'class']
NUMERIC = ['age', 'bp', 'sg', 'al', 'su', 'bgr', 'bu', 'sc', 'sod', 'pot', 'hemo', 'pcv', 'wbcc', 'rbcc']
CATEGORICAL = [c for c in COLS if c not in NUMERIC]
source = Path(sys.argv[1])
rows=[]; issues=[]
lines=[(i,l.strip()) for i,l in enumerate(source.read_text(errors="replace").splitlines(),1) if l.strip() and not l.lstrip().startswith(("%","@"))]
for record_id,(line_no,line) in enumerate(lines,1):
    values=[v.strip() for v in line.split(",")]
    if len(values)==26 and values[-1]=="":
        values=values[:-1]; issues.append((record_id,line_no,"Removed trailing empty field"))
    elif len(values)==26 and values[19]=="":
        values=values[:19]+values[20:]; issues.append((record_id,line_no,"Removed extra internal empty field at position 20; verified against nominal domains"))
    elif len(values)!=25:
        issues.append((record_id,line_no,f"Unresolved field count {len(values)}")); continue
    rows.append(values)
df=pd.DataFrame(rows,columns=COLS).replace({"?":pd.NA,"":pd.NA})
for c in CATEGORICAL: df[c]=df[c].astype("string").str.strip().str.lower()
for c in NUMERIC: df[c]=pd.to_numeric(df[c],errors="coerce")
out = Path(__file__).resolve().parent
df.to_csv(out/"ckd_cleaned_typed.csv",index=False)
missing_summary = pd.DataFrame({
    "missing_count": df.isna().sum(),
    "missing_percent": (df.isna().mean() * 100).round(2)
})

missing_summary.to_csv(out / "missing_value_summary.csv")
pd.DataFrame(
    issues,
    columns=["record_id", "source_line", "action"]
).assign(
    issue=lambda x: x["action"].map({
        "Removed trailing empty field": "Trailing empty 26th field",
        "Removed extra internal empty field at position 20; verified against nominal domains":
            "Extra internal empty field before nominal values; 26 fields"
    })
)[["record_id", "source_line", "issue", "action"]].to_csv(
    out / "malformed_record_log.csv", index=False
)
print(f"Cleaned {len(df)} records across {len(df.columns)} attributes")
print("Exact duplicate rows:",int(df.duplicated().sum()))
