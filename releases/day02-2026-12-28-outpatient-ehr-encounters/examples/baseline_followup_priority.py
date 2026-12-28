#!/usr/bin/env python3
"""Baseline model: predict follow-up priority (routine / soon / urgent) from structured EHR fields.

Features: age, sex, clinic, vitals, BMI, problem count, medication count, allergy count,
number of abnormal labs, and selected lab values (missing labs are median-imputed).
Models: majority-class baseline, multinomial logistic regression, random forest.
Evaluation: stratified 75/25 split, accuracy, macro-F1, per-class recall, confusion matrix.

Requires: pandas, scikit-learn (pyarrow only if reading Parquet).

Usage:
  python examples/baseline_followup_priority.py
  python examples/baseline_followup_priority.py --path full/outpatient_ehr_encounters_full.csv
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).resolve().parent
LABELS = ["routine", "soon", "urgent"]
LAB_TESTS = ["HbA1c", "LDL_cholesterol", "creatinine", "eGFR", "potassium", "TSH", "hemoglobin", "BNP"]


def find_default():
    root = HERE.parent
    for c in [root / "full" / "outpatient_ehr_encounters_full.csv",
              root / "sample" / "outpatient_ehr_encounters_sample.csv",
              root / "outpatient_ehr_encounters_sample.csv"]:
        if c.exists():
            return c
    kaggle_in = Path("/kaggle/input")
    if kaggle_in.exists():
        hits = sorted(kaggle_in.rglob("outpatient_ehr_encounters_*.csv"))
        if hits:
            return hits[-1]
    raise SystemExit("Could not find a dataset CSV; pass --path.")


def load_flat(path):
    path = Path(path)
    if path.suffix == ".csv":
        df = pd.read_csv(path)
        for col in ["problem_list_json", "medications_json", "allergies_json", "labs_json"]:
            df[col.replace("_json", "")] = df[col].apply(json.loads)
        return df
    if path.suffix == ".jsonl":
        rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    else:
        rows = pd.read_parquet(path).to_dict("records")
    flat = []
    for r in rows:
        d = dict(r["demographics"]); v = dict(r["vitals"])
        flat.append({
            "encounter_id": r["encounter_id"], "clinic": r["clinic"], "visit_type": r["visit_type"],
            "age_years": d["age_years"], "sex": d["sex"], "smoking_status": d["smoking_status"],
            **{k: v[k] for k in ["temperature_c", "heart_rate_bpm", "respiratory_rate_bpm", "systolic_bp_mmhg",
                                 "diastolic_bp_mmhg", "spo2_percent", "bmi"]},
            "problem_count": r["problem_count"], "medication_count": r["medication_count"],
            "problem_list": list(r["problem_list"]), "allergies": list(r["allergies"]), "labs": [dict(x) for x in r["labs"]],
            "follow_up_priority": r["follow_up_priority"],
        })
    return pd.DataFrame(flat)


def build_features(df):
    X = pd.DataFrame(index=df.index)
    for c in ["age_years", "temperature_c", "heart_rate_bpm", "respiratory_rate_bpm", "systolic_bp_mmhg",
              "diastolic_bp_mmhg", "spo2_percent", "bmi", "problem_count", "medication_count"]:
        X[c] = df[c].astype(float)
    X["allergy_count"] = df["allergies"].apply(len)
    X["abnormal_lab_count"] = df["labs"].apply(lambda ls: sum(1 for l in ls if l["flag"] != "normal"))
    for t in LAB_TESTS:
        X[f"lab_{t}"] = df["labs"].apply(lambda ls, t=t: next((float(l["value"]) for l in ls if l["test"] == t), np.nan))
    for c in ["clinic", "sex", "smoking_status", "visit_type"]:
        X[c] = df[c].astype(str)
    return X


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", default=None)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    path = Path(args.path) if args.path else find_default()
    df = load_flat(path)
    X = build_features(df)
    y = df["follow_up_priority"]
    print(f"Loaded {len(df)} encounters from {path}")
    print("Label distribution:", y.value_counts().to_dict())

    strat = y if y.value_counts().min() >= 2 else None
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=args.seed, stratify=strat)

    cat_cols = ["clinic", "sex", "smoking_status", "visit_type"]
    num_cols = [c for c in X.columns if c not in cat_cols]
    pre = ColumnTransformer([
        ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), num_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ])
    models = {
        "majority baseline": DummyClassifier(strategy="most_frequent"),
        "logistic regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "random forest": RandomForestClassifier(n_estimators=400, random_state=args.seed, class_weight="balanced"),
    }
    results = {}
    for name, clf in models.items():
        pipe = Pipeline([("pre", pre), ("clf", clf)])
        pipe.fit(X_tr, y_tr)
        pred = pipe.predict(X_te)
        results[name] = {"accuracy": round(accuracy_score(y_te, pred), 3),
                         "macro_f1": round(f1_score(y_te, pred, average="macro"), 3)}
        print(f"\n=== {name} ===")
        print(f"accuracy={results[name]['accuracy']}  macro_f1={results[name]['macro_f1']}")
        print(classification_report(y_te, pred, labels=LABELS, zero_division=0))
        print("confusion matrix (rows=true, cols=pred; order routine, soon, urgent):")
        print(confusion_matrix(y_te, pred, labels=LABELS))
        if name == "random forest":
            names = pipe.named_steps["pre"].get_feature_names_out()
            imp = pipe.named_steps["clf"].feature_importances_
            top = sorted(zip(names, imp), key=lambda x: -x[1])[:10]
            print("top random-forest features:")
            for n_, v_ in top:
                print(f"  {v_:.3f}  {n_}")
    print("\nSummary:", json.dumps(results))
    print("Note: labels are derived from a documented synthetic scoring rule with jitter, so models partly recover that rule.")


if __name__ == "__main__":
    main()
