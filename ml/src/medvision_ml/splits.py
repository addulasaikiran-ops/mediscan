from __future__ import annotations
import numpy as np
from sklearn.model_selection import GroupShuffleSplit

def patient_level_split(groups, test_size: float = 0.15, random_state: int = 42):
    """Return train/test row indices with patient groups kept intact."""
    groups = np.asarray(groups)
    if groups.ndim != 1 or len(groups) < 2:
        raise ValueError("groups must be a one-dimensional array with at least two rows")
    if not 0 < test_size < 1:
        raise ValueError("test_size must be between 0 and 1")
    if len(np.unique(groups)) < 2:
        raise ValueError("at least two distinct patient groups are required")
    splitter = GroupShuffleSplit(n_splits=1, test_size=test_size, random_state=random_state)
    train_idx, test_idx = next(splitter.split(np.zeros(len(groups)), groups=groups))
    if set(groups[train_idx]).intersection(set(groups[test_idx])):
        raise RuntimeError("patient leakage detected in generated split")
    return train_idx, test_idx
