#!/usr/bin/env python3
"""Quickstart loader for the Synthetic Outpatient EHR Encounter Records pack.

Loads JSONL, CSV or Parquet, prints summary statistics, and shows one record.
Standard library only for JSONL/CSV; Parquet needs pandas + pyarrow.

Usage:
  python examples/quickstart.py                       # auto-detects full/ or sample/ next to this folder
  python examples/quickstart.py --path sample/outpatient_ehr_encounters_sample.csv
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_default():
    root = HERE.parent
    candidates = [
        root / "full" / "outpatient_ehr_encounters_full.jsonl",
        root / "sample" / "outpatient_ehr_encounters_sample.jsonl",
        root / "outpatient_ehr_encounters_sample.jsonl",
        Path("sample/outpatient_ehr_encounters_sample.jsonl"),
        Path("/kaggle/input/synthetic-outpatient-ehr-encounters/sample/outpatient_ehr_encounters_sample.jsonl"),
    ]
    for c in candidates:
        if c.exists():
            return c
    # Kaggle mounts datasets under /kaggle/input/<slug>/ ; search recursively as a fallback
    kaggle_in = Path("/kaggle/input")
    if kaggle_in.exists():
        hits = sorted(kaggle_in.rglob("outpatient_ehr_encounters_*.jsonl"))
        if hits:
            return hits[0]
    raise SystemExit("Could not find a dataset file; pass --path.")


def load(path):
    path = Path(path)
    if path.suffix == ".jsonl":
        with open(path, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    if path.suffix == ".csv":
        rows = []
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                rows.append({
                    "encounter_id": row["encounter_id"],
                    "synthetic_patient_key": row["synthetic_patient_key"],
                    "clinic": row["clinic"],
                    "demographics": {"age_years": int(row["age_years"]), "sex": row["sex"], "age_band": row["age_band"]},
                    "vitals": {"systolic_bp_mmhg": int(row["systolic_bp_mmhg"]), "diastolic_bp_mmhg": int(row["diastolic_bp_mmhg"]),
                               "bmi": float(row["bmi"])},
                    "problem_list": json.loads(row["problem_list_json"]),
                    "medications": json.loads(row["medications_json"]),
                    "allergies": json.loads(row["allergies_json"]),
                    "labs": json.loads(row["labs_json"]),
                    "follow_up_priority": row["follow_up_priority"],
                })
        return rows
    if path.suffix == ".parquet":
        import pandas as pd
        df = pd.read_parquet(path)
        rows = []
        for rec in df.to_dict("records"):
            rec["problem_list"] = [dict(x) for x in rec["problem_list"]]
            rec["medications"] = [dict(x) for x in rec["medications"]]
            rec["demographics"] = dict(rec["demographics"])
            rec["vitals"] = dict(rec["vitals"])
            rows.append(rec)
        return rows
    raise SystemExit(f"Unsupported file type: {path.suffix}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", default=None)
    args = ap.parse_args()
    path = Path(args.path) if args.path else find_default()
    rows = load(path)
    print(f"Loaded {len(rows)} synthetic encounters from {path}")
    print("Synthetic patients:", len({r["synthetic_patient_key"] for r in rows}))
    print("\nEncounters per clinic:")
    for k, v in sorted(Counter(r["clinic"] for r in rows).items()):
        print(f"  {k:<30} {v}")
    print("\nFollow-up priority:")
    for k in ["routine", "soon", "urgent"]:
        print(f"  {k:<8} {sum(r['follow_up_priority'] == k for r in rows)}")
    probs = Counter(p["problem"] for r in rows for p in r["problem_list"])
    print("\nTop problems:")
    for k, v in probs.most_common(8):
        print(f"  {v:>4}  {k}")
    meds = Counter(m["medication"] for r in rows for m in r["medications"])
    print("\nTop medications:")
    for k, v in meds.most_common(8):
        print(f"  {v:>4}  {k}")
    print("\nExample record:")
    print(json.dumps(rows[0], indent=2, ensure_ascii=False, default=str)[:2500])


if __name__ == "__main__":
    main()
