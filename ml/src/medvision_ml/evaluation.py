"""Patient-disjoint, validation-thresholded evaluation for model comparison."""
from __future__ import annotations
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, roc_auc_score, roc_curve
from medvision_ml.model_registry import candidate

REQUIRED_COLUMNS = {"patient_id", "image_id", "split", "label", "target", "score"}

def evaluate_frame(frame: pd.DataFrame, model: str, test_dataset: str, independent_test_set: bool = False) -> dict:
    if not test_dataset.strip() or not independent_test_set:
        raise ValueError("Name the held-out test dataset and explicitly attest that it is independent of all training sources.")
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"Missing CSV columns: {', '.join(sorted(missing))}")
    if frame.empty or frame[list(REQUIRED_COLUMNS)].isna().any().any():
        raise ValueError("Prediction data must be non-empty and contain no missing required values.")
    if not set(frame["split"]).issubset({"train", "validation", "test"}):
        raise ValueError("split must contain only train, validation, or test.")
    if not set(frame["target"].unique()).issubset({0, 1}):
        raise ValueError("target must be binary (0 or 1).")
    scores_all = frame["score"].to_numpy(dtype=float)
    if not np.isfinite(scores_all).all() or ((scores_all < 0) | (scores_all > 1)).any():
        raise ValueError("score values must be finite and in [0, 1].")
    if frame.groupby("patient_id")["split"].nunique().max() != 1:
        raise ValueError("Patient leakage: every patient must belong to exactly one split.")
    if frame.duplicated(["image_id", "label"]).any():
        raise ValueError("Each image_id/label pair must appear at most once.")
    spec = candidate(model)
    unknown = set(frame["label"]) - set(spec["labels"])
    if unknown:
        raise ValueError(f"Labels not valid for {model}: {', '.join(sorted(unknown))}")
    validation, test = frame[frame["split"] == "validation"], frame[frame["split"] == "test"]
    if validation.empty or test.empty:
        raise ValueError("Both validation and test rows are required.")
    results = {}
    for label in spec["labels"]:
        val, held = validation[validation["label"] == label], test[test["label"] == label]
        if val.empty or held.empty:
            results[label] = {"status": "not_evaluable", "reason": "missing_validation_or_test_rows"}
            continue
        yv, sv = val["target"].to_numpy(), val["score"].to_numpy(dtype=float)
        if np.unique(yv).size != 2:
            raise ValueError(f"{label}: validation requires positive and negative examples.")
        fpr, tpr, thresholds = roc_curve(yv, sv)
        threshold = float(thresholds[int(np.argmax(tpr - fpr))])
        y, scores = held["target"].to_numpy(), held["score"].to_numpy(dtype=float)
        if np.unique(y).size != 2:
            results[label] = {"status": "not_evaluable", "reason": "test_label_has_only_one_class",
                              "validation_threshold_youden": threshold, "test_samples": int(len(held))}
            continue
        predicted, positives, negatives = scores >= threshold, y == 1, y == 0
        results[label] = {
            "status": "evaluated", "test_samples": int(len(held)),
            "validation_threshold_youden": threshold, "auroc": float(roc_auc_score(y, scores)),
            "auprc": float(average_precision_score(y, scores)),
            "sensitivity": float((predicted & positives).sum() / positives.sum()),
            "specificity": float((~predicted & negatives).sum() / negatives.sum()),
        }
    return {"candidate": model, "weights_name": spec["weights_name"], "test_dataset": test_dataset,
            "patient_disjointness_check": "passed", "independent_test_set_attested_by_operator": True,
            "threshold_selection": "validation_only_youden_j",
            "test_metrics": results, "clinical_validation": False, "production_approval": False,
            "notice": "Research evaluation only; metrics do not establish clinical utility."}
