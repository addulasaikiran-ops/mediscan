"""TorchXRayVision candidate metadata; candidates are not production-approved."""
from __future__ import annotations

ALL_LABELS = (
    "Atelectasis", "Consolidation", "Infiltration", "Pneumothorax",
    "Edema", "Emphysema", "Fibrosis", "Effusion", "Pneumonia",
    "Pleural_Thickening", "Cardiomegaly", "Nodule", "Mass", "Hernia",
    "Lung Lesion", "Fracture", "Lung Opacity", "Enlarged Cardiomediastinum",
)
NIH_LABELS = ALL_LABELS[:14]

CANDIDATES = {
    "all": {
        "weights_name": "densenet121-res224-all",
        "architecture": "DenseNet-121",
        "labels": ALL_LABELS,
        "source_url": (
            "https://github.com/mlmed/torchxrayvision/releases/download/v1/"
            "nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121-"
            "d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt"
        ),
        "training_sources": ("NIH", "PadChest", "CheXpert", "MIMIC-CXR", "Google-labelled NIH", "OpenI", "RSNA"),
        "input_resolution": 224,
    },
    "nih": {
        "weights_name": "densenet121-res224-nih",
        "architecture": "DenseNet-121",
        "labels": NIH_LABELS,
        "source_url": (
            "https://github.com/mlmed/torchxrayvision/releases/download/v1/"
            "nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt"
        ),
        "training_sources": ("NIH ChestX-ray14",),
        "input_resolution": 224,
    },
}


def candidate(name: str) -> dict:
    """Return a defensive copy of a registered candidate."""
    if name not in CANDIDATES:
        raise ValueError(f"Unknown candidate {name!r}; choose one of: {', '.join(CANDIDATES)}")
    return {**CANDIDATES[name], "labels": tuple(CANDIDATES[name]["labels"])}
