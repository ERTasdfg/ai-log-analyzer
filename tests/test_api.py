from fastapi.testclient import TestClient

from src.api import app


client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok"
    }



def test_analyze_api():
    payload = {
        "logs": [
            {
                "request_id": "r001",
                "user": "alice",
                "model": "chat",
                "status": 200,
                "tokens": 100,
                "latency_ms": 300
            },
            {
                "request_id": "r002",
                "user": "bob",
                "model": "chat",
                "status": 500,
                "tokens": 0,
                "latency_ms": 500
            }
        ],
        "slow_threshold": 400
    }

    response = client.post(
        "/analyze",
        json=payload
    )

    assert response.status_code == 200

    report = response.json()

    assert report["valid_request_count"] == 2
    assert report["success_count"] == 1
    assert report["failure_count"] == 1
    assert report["slow_request_ids"] == ["r002"]
    assert report["slow_request_count"] == 1
    assert report["max_latency_request"] == {
        "request_id": "r002",
        "latency_ms": 500
    }


def test_analyze_api_rejects_negative_threshold():
    payload = {
        "logs": [],
        "slow_threshold": -1
    }

    response = client.post(
        "/analyze",
        json=payload
    )

    assert response.status_code == 422


def test_analyze_api_rejects_missing_field():
    payload = {
        "logs": [
            {
                "request_id": "r001",
                "model": "chat",
                "status": 200,
                "tokens": 100,
                "latency_ms": 300
            }
        ]
    }
    response = client.post(
        "/analyze",
        json=payload
    )
    assert response.status_code == 422