from __future__ import annotations
import torch
import torch.nn.functional as F

def train_one_epoch(model, loader, optimizer, device: str):
    """One masked multi-label BCE epoch; NaN targets are ignored.

    Each batch must yield (images, labels), with labels shaped [N, classes].
    This helper is not a complete dataset/training experiment pipeline.
    """
    model.train()
    total_loss, observed = 0.0, 0
    for images, labels in loader:
        images = images.to(device)
        labels = labels.to(device=device, dtype=torch.float32)
        mask = torch.isfinite(labels)
        if not mask.any():
            continue
        optimizer.zero_grad(set_to_none=True)
        logits = model(images)
        if logits.shape != labels.shape:
            raise ValueError("model output shape must match label shape")
        safe_labels = torch.nan_to_num(labels, nan=0.0)
        element_loss = F.binary_cross_entropy_with_logits(logits, safe_labels, reduction="none")
        loss = (element_loss * mask).sum() / mask.sum()
        loss.backward()
        optimizer.step()
        total_loss += float(loss.detach()) * int(mask.sum())
        observed += int(mask.sum())
    return {"loss": total_loss / observed if observed else None, "observed_labels": observed}
