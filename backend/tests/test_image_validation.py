from io import BytesIO
from PIL import Image
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def png_bytes():
    image = Image.new("L", (64,64), color=120)
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()

def test_validate_png_does_not_persist_or_infer():
    response = client.post("/api/v1/images/validate", files={"file":("sample.png",png_bytes(),"image/png")})
    assert response.status_code == 200
    body = response.json()
    assert body["format"] == "PNG"
    assert body["persisted"] is False
    assert "no model inference" in body["notice"]

def test_rejects_non_image_upload():
    response = client.post("/api/v1/images/validate", files={"file":("notes.txt",b"not an image","text/plain")})
    assert response.status_code == 415
