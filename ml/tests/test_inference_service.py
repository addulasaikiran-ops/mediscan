import io

from fastapi.testclient import TestClient
from PIL import Image

from medvision_ml import service

client = TestClient(service.app)


def png_bytes():
    buffer = io.BytesIO()
    Image.new("L", (64, 64), color=128).save(buffer, format="PNG")
    return buffer.getvalue()


def test_health_does_not_claim_model_readiness(monkeypatch):
    monkeypatch.delenv("MODEL_CHECKPOINT_PATH", raising=False)
    monkeypatch.delenv("MODEL_LABELS_JSON", raising=False)
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json()["ready"] is False


def test_prediction_requires_internal_token(monkeypatch):
    monkeypatch.setenv("INFERENCE_API_TOKEN", "test-secret")
    response = client.post(
        "/v1/predict",
        files={"file": ("sample.png", png_bytes(), "image/png")},
    )
    assert response.status_code == 401


def test_prediction_fails_closed_without_trained_checkpoint(monkeypatch):
    monkeypatch.setenv("INFERENCE_API_TOKEN", "test-secret")
    monkeypatch.setenv("MODEL_LABELS_JSON", '["finding_a"]')
    monkeypatch.setenv("MODEL_CHECKPOINT_PATH", "/does/not/exist/model.pt")
    service._load_runtime.cache_clear()
    try:
        response = client.post(
            "/v1/predict",
            headers={"Authorization": "Bearer test-secret"},
            files={"file": ("sample.png", png_bytes(), "image/png")},
        )
    finally:
        service._load_runtime.cache_clear()
    assert response.status_code == 503
    assert "inference is disabled" in response.json()["detail"]


def test_prediction_rejects_non_image(monkeypatch):
    monkeypatch.setenv("INFERENCE_API_TOKEN", "test-secret")
    response = client.post(
        "/v1/predict",
        headers={"Authorization": "Bearer test-secret"},
        files={"file": ("bad.txt", b"not an image", "text/plain")},
    )
    assert response.status_code == 415
