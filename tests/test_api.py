import time

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)
headers = {"x-api-key": "startup-demo-key"}


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_requires_api_key() -> None:
    response = client.post("/v1/generations", json={"prompt": "A cinematic drone shot in a neon city"})
    assert response.status_code == 401


def test_generation_flow() -> None:
    create = client.post(
        "/v1/generations",
        headers=headers,
        json={"prompt": "A cinematic drone shot in a neon city", "duration_seconds": 5, "aspect_ratio": "16:9"},
    )
    assert create.status_code == 200
    payload = create.json()
    assert payload["status"] == "queued"

    job_id = payload["job_id"]
    time.sleep(0.3)

    detail = client.get(f"/v1/generations/{job_id}", headers=headers)
    assert detail.status_code == 200
    job = detail.json()
    assert job["status"] in {"processing", "completed"}
    if job["status"] == "completed":
        assert job["output_url"] is not None


def test_preview_page() -> None:
    response = client.get("/preview")
    assert response.status_code == 200
    assert "Preview: AI Video Generation MVP" in response.text
