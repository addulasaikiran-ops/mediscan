"""Internal research-only inference API. Requires a trusted trained checkpoint."""
from __future__ import annotations

import hmac
import io
import json
import os
from functools import lru_cache

from fastapi import Depends, FastAPI, File, Header, HTTPException, UploadFile
from PIL import Image, ImageOps, UnidentifiedImageError

app = FastAPI(
    title="Mediscan Research Inference",
    version="0.1.0",
    description="Internal research inference only. Not a clinical diagnostic service.",
)

MAX_UPLOAD_BYTES = int(os.getenv("INFERENCE_MAX_UPLOAD_BYTES", str(20 * 1024 * 1024)))
SUPPORTED_FORMATS = {"JPEG", "PNG", "WEBP"}


def _labels() -> list[str]:
    try:
        labels = json.loads(os.getenv("MODEL_LABELS_JSON", "[]"))
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=503, detail="MODEL_LABELS_JSON is invalid.") from exc
    if not isinstance(labels, list) or not labels or not all(isinstance(x, str) and x.strip() for x in labels):
        raise HTTPException(status_code=503, detail="A non-empty MODEL_LABELS_JSON list is required.")
    if len(set(labels)) != len(labels):
        raise HTTPException(status_code=503, detail="Model labels must be unique.")
    return labels


def _require_internal_token(authorization: str | None = Header(default=None)) -> None:
    expected = os.getenv("INFERENCE_API_TOKEN", "")
    if not expected:
        raise HTTPException(status_code=503, detail="Inference service authentication is not configured.")
    scheme, _, supplied = (authorization or "").partition(" ")
    if scheme.lower() != "bearer" or not supplied or not hmac.compare_digest(supplied, expected):
        raise HTTPException(status_code=401, detail="A valid internal Bearer token is required.")


@lru_cache(maxsize=1)
def _load_runtime():
    checkpoint = os.getenv("MODEL_CHECKPOINT_PATH", "")
    if not checkpoint or not os.path.isfile(checkpoint):
        raise RuntimeError("A trusted trained checkpoint is not configured.")
    labels = _labels()
    architecture = os.getenv("MODEL_ARCHITECTURE", "densenet121")
    version = os.getenv("MODEL_VERSION", "unregistered")
    try:
        image_size = int(os.getenv("MODEL_IMAGE_SIZE", "224"))
    except ValueError as exc:
        raise RuntimeError("MODEL_IMAGE_SIZE must be an integer.") from exc
    if image_size < 32 or image_size > 1024:
        raise RuntimeError("MODEL_IMAGE_SIZE must be between 32 and 1024.")

    import torch
    from medvision_ml.inference import load_classifier

    model, device = load_classifier(architecture, len(labels), checkpoint)
    return model, device, labels, version, image_size, torch


@app.get("/health")
def health():
    return {"status": "ok", "service": "mediscan-inference", "research_only": True}


@app.get("/ready")
def readiness():
    checkpoint = os.getenv("MODEL_CHECKPOINT_PATH", "")
    configured = bool(checkpoint and os.path.isfile(checkpoint))
    try:
        labels = _labels()
    except HTTPException:
        labels = []
    return {
        "ready": configured and bool(labels) and bool(os.getenv("INFERENCE_API_TOKEN")),
        "checkpoint_configured": configured,
        "labels_configured": bool(labels),
        "authentication_configured": bool(os.getenv("INFERENCE_API_TOKEN")),
        "model_version": os.getenv("MODEL_VERSION", "unregistered"),
    }


@app.post("/v1/predict", dependencies=[Depends(_require_internal_token)])
async def predict(file: UploadFile = File(...)):
    content = await file.read(MAX_UPLOAD_BYTES + 1)
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded image is empty.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="The uploaded image exceeds the size limit.")

    try:
        with Image.open(io.BytesIO(content)) as source:
            image_format = source.format
            if image_format not in SUPPORTED_FORMATS or getattr(source, "n_frames", 1) != 1:
                raise HTTPException(status_code=415, detail="Only single-frame JPEG, PNG, and WEBP images are supported.")
            source.verify()
        with Image.open(io.BytesIO(content)) as source:
            image = ImageOps.grayscale(source)
            image = ImageOps.pad(image, (224, 224), method=Image.Resampling.BILINEAR, color=0)
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise HTTPException(status_code=415, detail="The file is not a supported, readable image.")

    try:
        model, device, labels, version, image_size, torch = _load_runtime()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="No usable trained model is configured; inference is disabled.") from exc

    if image_size != 224:
        image = ImageOps.pad(image, (image_size, image_size), method=Image.Resampling.BILINEAR, color=0)
    tensor = torch.from_numpy(__import__("numpy").array(image, dtype="float32") / 255.0).unsqueeze(0).unsqueeze(0)
    tensor = tensor.to(device)
    with torch.inference_mode():
        probabilities = torch.sigmoid(model(tensor)).squeeze(0).detach().cpu().tolist()

    if len(probabilities) != len(labels):
        raise HTTPException(status_code=500, detail="Model output count does not match the configured label map.")
    return {
        "model_version": version,
        "architecture": os.getenv("MODEL_ARCHITECTURE", "densenet121"),
        "preprocessing_version": f"grayscale-pad-{image_size}-v1",
        "scores": [{"label": label, "score": float(score)} for label, score in zip(labels, probabilities)],
        "interpretation": None,
        "notice": "Research scores only. Not a diagnosis, screening result, or basis for patient-care decisions.",
    }
