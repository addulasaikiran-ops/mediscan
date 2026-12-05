from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health_endpoint_reports_research_scaffold():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["clinical_validation"] == "not_validated"
