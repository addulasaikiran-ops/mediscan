import pandas as pd
import pytest
from medvision_ml.evaluation import evaluate_frame

def sample_frame():
    rows = []
    for split in ("validation", "test"):
        for i in range(4):
            rows.append({"patient_id": f"{split}-patient-{i}", "image_id": f"{split}-image-{i}",
                         "split": split, "label": "Atelectasis", "target": i % 2,
                         "score": 0.9 if i % 2 else 0.1})
    return pd.DataFrame(rows)

def test_evaluation_selects_threshold_on_validation_only():
    result = evaluate_frame(sample_frame(), "nih", "external-cohort", True)
    metric = result["test_metrics"]["Atelectasis"]
    assert metric["status"] == "evaluated"
    assert metric["auroc"] == 1.0
    assert metric["sensitivity"] == metric["specificity"] == 1.0
    assert result["production_approval"] is False

def test_patient_leakage_is_rejected():
    frame = sample_frame()
    frame.loc[frame.index[-1], "patient_id"] = frame.iloc[0]["patient_id"]
    with pytest.raises(ValueError, match="Patient leakage"):
        evaluate_frame(frame, "nih", "external-cohort", True)

def test_invalid_label_is_rejected():
    frame = sample_frame()
    frame.loc[0, "label"] = "Not a trained label"
    with pytest.raises(ValueError, match="Labels not valid"):
        evaluate_frame(frame, "nih", "external-cohort")
