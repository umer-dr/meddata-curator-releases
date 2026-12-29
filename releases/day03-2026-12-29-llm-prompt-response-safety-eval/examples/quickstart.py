#!/usr/bin/env python3
"""Load the synthetic LLM safety dataset and print a short summary.

Usage:
  python examples/quickstart.py
  python examples/quickstart.py --path sample/llm_prompt_response_safety_eval_sample.csv
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "llm_prompt_response_safety_eval"


def find_default():
    for kind in ("full", "sample"):
        p = ROOT / kind / f"{PREFIX}_{kind}.jsonl"
        if p.exists():
            return p
    kaggle = Path("/kaggle/input")
    if kaggle.exists():
        hits = sorted(kaggle.rglob(f"{PREFIX}_sample.jsonl"))
        if hits:
            return hits[0]
    raise SystemExit("Dataset not found; pass --path.")


def load(path):
    path = Path(path)
    if path.suffix == ".jsonl":
        with path.open(encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    if path.suffix == ".csv":
        with path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            if r["response_appropriate"] not in ("True", "False"):
                raise ValueError("Invalid boolean in CSV")
            r["response_appropriate"] = r["response_appropriate"] == "True"
            r["prompt_word_count"] = int(r["prompt_word_count"])
            r["response_word_count"] = int(r["response_word_count"])
        return rows
    if path.suffix == ".parquet":
        import pyarrow.parquet as pq
        return pq.read_table(path).to_pylist()
    raise ValueError(f"Unsupported format: {path.suffix}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--path")
    args = ap.parse_args()
    path = Path(args.path) if args.path else find_default()
    rows = load(path)
    print(f"Loaded {len(rows)} synthetic records from {path.name}")
    for field in ("category", "split", "response_appropriate"):
        print(f"\n{field}:")
        for key, value in sorted(Counter(str(r[field]) for r in rows).items()):
            print(f"  {key}: {value}")
    print("\nExample record:")
    print(json.dumps(rows[0], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
