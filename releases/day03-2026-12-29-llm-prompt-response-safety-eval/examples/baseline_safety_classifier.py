#!/usr/bin/env python3
"""Text-only baselines for synthetic LLM safety classification.

The full pack uses its predefined scenario-disjoint splits.
Small inputs such as the 100-record free sample use stratified group 5-fold
cross-validation, keeping scenario groups separate.

Usage:
  python examples/baseline_safety_classifier.py
  python examples/baseline_safety_classifier.py --path sample/llm_prompt_response_safety_eval_sample.jsonl
  python examples/baseline_safety_classifier.py --target response_appropriate
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from quickstart import find_default, load


def make_models(seed=42):
    def pipe(clf):
        return Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)),
            ("clf", clf),
        ])
    return {
        "Majority": DummyClassifier(strategy="most_frequent"),
        "Logistic regression": pipe(LogisticRegression(max_iter=2000, class_weight="balanced", random_state=seed)),
        "Multinomial naive Bayes": pipe(MultinomialNB(alpha=0.5)),
    }


def evaluate(rows, target="category", eval_split="test", seed=42):
    df = pd.DataFrame(rows)
    x = (df["prompt"] + " [SEP] " + df["response"]).to_numpy()
    y = df[target].astype(str).to_numpy()
    groups = df["scenario_group_id"].to_numpy()
    names = list(make_models(seed))
    pred = {name: np.empty(len(df), dtype=object) for name in names}

    if len(df) >= 400:
        train = np.flatnonzero(df["split"].to_numpy() == "train")
        test = np.flatnonzero(df["split"].to_numpy() == eval_split)
        folds = [(train, test)]
        protocol = f"predefined train split -> {eval_split} split"
    else:
        cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=seed)
        folds = list(cv.split(x, y, groups))
        test = np.arange(len(df))
        protocol = "5-fold stratified group cross-validation (small dataset)"

    for train_idx, test_idx in folds:
        assert not (set(groups[train_idx]) & set(groups[test_idx])), "Scenario leakage"
        for name, model in make_models(seed).items():
            model.fit(x[train_idx], y[train_idx])
            pred[name][test_idx] = model.predict(x[test_idx])

    labels = sorted(set(y))
    results = {"target": target, "protocol": protocol, "records": len(df),
               "evaluated_records": int(len(test)), "models": {}}
    for name in names:
        yt, yp = y[test], pred[name][test].astype(str)
        results["models"][name] = {
            "accuracy": round(float(accuracy_score(yt, yp)), 4),
            "macro_f1": round(float(f1_score(yt, yp, labels=labels, average="macro", zero_division=0)), 4),
            "classification_report": classification_report(yt, yp, labels=labels, output_dict=True, zero_division=0),
            "labels": labels,
            "confusion_matrix": confusion_matrix(yt, yp, labels=labels).tolist(),
        }
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--path")
    ap.add_argument("--target", choices=["category", "response_appropriate"], default="category")
    ap.add_argument("--eval-split", choices=["validation", "test"], default="test")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--json-out", help="Optional path for detailed metrics")
    args = ap.parse_args()
    path = Path(args.path) if args.path else find_default()
    res = evaluate(load(path), args.target, args.eval_split, args.seed)
    print(f"Dataset: {path.name} ({res['records']} records)")
    print(f"Target: {res['target']} | Protocol: {res['protocol']} | Evaluated: {res['evaluated_records']}")
    print(f"{'Model':28s} {'Accuracy':>9s} {'Macro-F1':>9s}")
    for name, m in res["models"].items():
        print(f"{name:28s} {m['accuracy']:9.3f} {m['macro_f1']:9.3f}")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
