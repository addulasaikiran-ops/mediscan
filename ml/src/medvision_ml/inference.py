from __future__ import annotations
from pathlib import Path
import torch
from medvision_ml.models import build_classifier

def load_classifier(architecture: str, num_labels: int, checkpoint_path: str | Path, device: str | None = None):
    """Load a trusted local state-dict checkpoint; never load untrusted artifacts."""
    checkpoint = Path(checkpoint_path)
    if not checkpoint.is_file():
        raise FileNotFoundError(f"Model checkpoint not found: {checkpoint}")
    resolved_device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    model = build_classifier(architecture, num_labels, pretrained=False)
    state = torch.load(checkpoint, map_location=resolved_device, weights_only=True)
    if isinstance(state, dict) and "state_dict" in state:
        state = state["state_dict"]
    model.load_state_dict(state, strict=True)
    model.to(resolved_device)
    model.eval()
    return model, resolved_device

@torch.inference_mode()
def predict_logits(model, batch, device: str):
    """Return raw logits; callers apply documented label mapping and sigmoid."""
    model.eval()
    return model(batch.to(device))
