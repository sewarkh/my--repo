"""Create an Evidently drift report from the two supplied churn datasets.
Run from the repository root after: pip install -r requirements-mlops.txt
"""
import json
from pathlib import Path

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

ROOT = Path(__file__).resolve().parents[1]
reference = pd.read_csv(ROOT / "data" / "churn_v1.csv")
current = pd.read_csv(ROOT / "data" / "churn_v2.csv")

# Use a deliberately shifted copy of the current data for a visible, repeatable demo.
# This is a demonstration dataset, not evidence of production drift.
shifted = current.copy()
if "monthly_fee" in shifted.columns:
    shifted["monthly_fee"] = shifted["monthly_fee"] * 1.35
elif "monthly_charges" in shifted.columns:
    shifted["monthly_charges"] = shifted["monthly_charges"] * 1.35

report = Report(metrics=[DataDriftPreset()])
result = report.run(reference_data=reference, current_data=shifted)
out = ROOT / "reports"
out.mkdir(exist_ok=True)
result.save_html(str(out / "drift-report.html"))
(out / "drift-summary.json").write_text(json.dumps(result.dict(), default=str, indent=2))
print(f"Saved report to {out / 'drift-report.html'}")
