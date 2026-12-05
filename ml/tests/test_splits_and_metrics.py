import numpy as np
import pytest
from medvision_ml.splits import patient_level_split
from medvision_ml.metrics import evaluate_multilabel

def test_patient_split_has_no_group_overlap():
    groups = np.repeat(np.arange(20), 2)
    train, test = patient_level_split(groups, test_size=0.2, random_state=7)
    assert set(groups[train]).isdisjoint(set(groups[test]))

def test_patient_split_requires_multiple_groups():
    with pytest.raises(ValueError):
        patient_level_split([1, 1, 1])

def test_multilabel_metrics_ignore_missing_targets():
    y = np.array([[1, 0], [0, 1], [1, np.nan], [0, 0]])
    p = np.array([[.9, .2], [.1, .8], [.7, .4], [.3, .1]])
    result = evaluate_multilabel(y, p)
    assert result["0"]["support"] == 4
    assert result["0"]["roc_auc"] == 1.0
    assert result["1"]["support"] == 3

def test_auc_is_none_when_class_has_one_observed_value():
    result = evaluate_multilabel([[1], [1]], [[.8], [.9]])
    assert result["0"]["roc_auc"] is None
