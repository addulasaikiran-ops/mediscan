from __future__ import annotations
import numpy as np
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score

def evaluate_multilabel(y_true, probabilities, thresholds=0.5):
    """Evaluate multilabel outputs; NaN targets are excluded per class.

    Returns per-class metrics. ROC-AUC is None when a class has only one
    observed target value. The caller must supply labels in documented order.
    """
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(probabilities, dtype=float)
    if y.ndim != 2 or p.shape != y.shape:
        raise ValueError("y_true and probabilities must be matching 2D arrays")
    if np.any((p[np.isfinite(p)] < 0) | (p[np.isfinite(p)] > 1)):
        raise ValueError("probabilities must be in [0, 1]")
    threshold_array = np.asarray(thresholds, dtype=float)
    if threshold_array.ndim == 0:
        threshold_array = np.repeat(threshold_array, y.shape[1])
    if threshold_array.shape != (y.shape[1],):
        raise ValueError("thresholds must be scalar or one value per class")
    results = {}
    for index in range(y.shape[1]):
        mask = np.isfinite(y[:, index]) & np.isfinite(p[:, index])
        truth = y[mask, index].astype(int)
        scores = p[mask, index]
        if not len(truth):
            results[str(index)] = {"support": 0, "precision": None, "recall": None, "f1": None, "roc_auc": None}
            continue
        if not np.isin(truth, [0, 1]).all():
            raise ValueError("observed targets must be binary (0 or 1)")
        predicted = scores >= threshold_array[index]
        auc = float(roc_auc_score(truth, scores)) if len(np.unique(truth)) == 2 else None
        results[str(index)] = {
            "support": int(len(truth)),
            "precision": float(precision_score(truth, predicted, zero_division=0)),
            "recall": float(recall_score(truth, predicted, zero_division=0)),
            "f1": float(f1_score(truth, predicted, zero_division=0)),
            "roc_auc": auc,
        }
    return results
