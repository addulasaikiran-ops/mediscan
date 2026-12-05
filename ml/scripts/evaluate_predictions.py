"""Evaluate CSV predictions: patient_id,image_id,split,label,target,score."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
from medvision_ml.evaluation import evaluate_frame

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--model", choices=("all", "nih"), required=True)
    parser.add_argument("--test-dataset", required=True)
    parser.add_argument("--independent-test-set", action="store_true", help="Attest test data has no patient or dataset overlap with training sources.")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = evaluate_frame(pd.read_csv(args.csv), args.model, args.test_dataset, args.independent_test_set)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
