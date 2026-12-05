from __future__ import annotations
import torch
import torch.nn as nn
from torchvision import models


def _adapt_first_convolution(conv: nn.Conv2d, pretrained: bool) -> nn.Conv2d:
    """Adapt RGB pretrained stem weights to a single grayscale input channel."""
    replacement = nn.Conv2d(
        in_channels=1,
        out_channels=conv.out_channels,
        kernel_size=conv.kernel_size,
        stride=conv.stride,
        padding=conv.padding,
        dilation=conv.dilation,
        groups=conv.groups,
        bias=conv.bias is not None,
        padding_mode=conv.padding_mode,
    )
    if pretrained:
        with torch.no_grad():
            replacement.weight.copy_(conv.weight.mean(dim=1, keepdim=True))
            if conv.bias is not None:
                replacement.bias.copy_(conv.bias)
    return replacement


def build_classifier(architecture: str, num_labels: int, pretrained: bool = False) -> nn.Module:
    """Build a grayscale multi-label classifier; apply sigmoid to logits."""
    if num_labels < 1:
        raise ValueError("num_labels must be positive")
    if architecture == "resnet50":
        weights = models.ResNet50_Weights.DEFAULT if pretrained else None
        model = models.resnet50(weights=weights)
        model.conv1 = _adapt_first_convolution(model.conv1, pretrained)
        model.fc = nn.Linear(model.fc.in_features, num_labels)
        return model
    if architecture == "densenet121":
        weights = models.DenseNet121_Weights.DEFAULT if pretrained else None
        model = models.densenet121(weights=weights)
        model.features.conv0 = _adapt_first_convolution(model.features.conv0, pretrained)
        model.classifier = nn.Linear(model.classifier.in_features, num_labels)
        return model
    raise ValueError(f"Unsupported architecture: {architecture}")
