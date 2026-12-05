from io import BytesIO
from types import SimpleNamespace

from fastapi.testclient import TestClient
from PIL import Image

from app.api.routes import scans
from app.core.auth import get_current_user
from app.main import app

client = TestClient(app)


def png_bytes():
    image = Image.new("L", (64, 64), color=120)
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


class FakeQuery:
    def __init__(self, table, state):
        self.table = table
        self.state = state
        self.filters = {}

    def insert(self, payload):
        self.state["inserted"].append((self.table, payload))
        if self.table == "scans":
            self.state["scan"] = {"id": payload["id"], **payload, "status": "uploaded"}
            return self
        self.state["job"] = {"id": "job-123", **payload, "status": "queued"}
        return self

    def execute(self):
        if self.table == "scans":
            return SimpleNamespace(data=[self.state["scan"]])
        return SimpleNamespace(data=[self.state["job"]])


class FakeBucket:
    def __init__(self, state):
        self.state = state

    def upload(self, path, content, file_options):
        self.state["uploaded"] = (path, content, file_options)

    def remove(self, paths):
        self.state["removed"] = paths


class FakeClient:
    def __init__(self):
        self.state = {"inserted": []}
        self.storage = SimpleNamespace(from_=lambda bucket: FakeBucket(self.state))

    def table(self, name):
        return FakeQuery(name, self.state)


def test_scan_upload_requires_authentication():
    response = client.post(
        "/api/v1/scans",
        files={"file": ("sample.png", png_bytes(), "image/png")},
    )
    assert response.status_code == 401


def test_scan_upload_stores_private_object_and_creates_job(monkeypatch):
    fake = FakeClient()
    monkeypatch.setattr(scans, "get_supabase_admin", lambda: fake)
    app.dependency_overrides[get_current_user] = lambda: {"id": "user-123", "email": "researcher@example.test"}
    try:
        response = client.post(
            "/api/v1/scans",
            files={"file": ("sample.png", png_bytes(), "image/png")},
        )
    finally:
        app.dependency_overrides.pop(get_current_user, None)

    assert response.status_code == 201
    body = response.json()
    assert body["scan"]["user_id"] == "user-123"
    assert body["analysis_job"]["status"] == "queued"
    assert fake.state["uploaded"][0].startswith("user-123/")
    assert fake.state["uploaded"][2]["content-type"] == "image/png"
    assert [table for table, _ in fake.state["inserted"]] == ["scans", "analysis_jobs"]
    assert "no model inference" in body["notice"]
