from medvision_ml.model_registry import ALL_LABELS, NIH_LABELS, candidate

def test_multi_dataset_has_all_eighteen_labels():
    spec = candidate("all")
    assert spec["weights_name"] == "densenet121-res224-all"
    assert len(spec["labels"]) == 18
    assert spec["labels"] == ALL_LABELS

def test_nih_candidate_exposes_only_fourteen_trained_labels():
    spec = candidate("nih")
    assert spec["weights_name"] == "densenet121-res224-nih"
    assert len(spec["labels"]) == 14
    assert spec["labels"] == NIH_LABELS

def test_unknown_candidate_rejected():
    try:
        candidate("unknown")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown candidate should fail")
