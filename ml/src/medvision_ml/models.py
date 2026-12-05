from __future__ import annotations
import torch.nn as nn
from torchvision import models

def build_classifier(architecture: str, num_labels: int, pretrained: bool = False) -> nn.Module:
    """Build a multi-label classifier; apply sigmoid to logits at inference."""
    if num_labels < 1:
        raise ValueError("num_labels must be positive")
    if architecture == "resnet50":
        weights = models.ResNet50_Weights.DEFAULT if pretrained else None
        model = models.resnet50(weights=weights)
        model.fc = nn.Linear(model.fc.in_features, num_labels)
        return model
    if architecture == "densenet121":
        weights = models.DenseNet121_Weights.DEFAULT if pretrained else None
        model = models.densenet121(weights=weights)
        model.classifier = nn.Linear(model.classifier.in_features, num_labels)
        return model
    raise ValueError(f"Unsupported architecture: {architecture}")
