from src.analyzer import analyze_logs


def test_analyze_logs_handles_special_requests():
    logs = [
        {
            "request_id": "r001",
            "user": "alice",
            "model": "chat",
            "status": 200,
            "tokens": 100,
            "latency_ms": 850
        },
        {
            "request_id": "r002",
            "user": "bob",
            "model": "chat",
            "status": 500,
            "tokens": 0,
            "latency_ms": 1300
        },
        {
            "request_id": "r001",
            "user": "alice",
            "model": "chat",
            "status": 200,
            "tokens": 100,
            "latency_ms": 850
        },
        {
            "request_id": "r003",
            "user": "carol",
            "model": "embedding",
            "status": 200,
            "tokens": 50,
            "latency_ms": -5
        }
    ]

    report = analyze_logs(logs)

    assert report["valid_request_count"] == 2
    assert report["success_count"] == 1
    assert report["failure_count"] == 1
    assert report["duplicate_request_ids"] == ["r001"]
    assert report["invalid_request_ids"] == ["r003"]
    assert report["slow_request_ids"] == ["r001", "r002"]
    assert report["slow_request_count"] == 2
    assert report["max_latency_request"] == {
        "request_id": "r002",
        "latency_ms": 1300
    }


def test_analyze_logs_with_empty_list():
    logs = []
    report = analyze_logs(logs)
    assert report["valid_request_count"] == 0
    assert report["success_count"] == 0
    assert report["failure_count"] == 0
    assert report["duplicate_request_ids"] == []
    assert report["invalid_request_ids"] == []
    assert report["slow_request_ids"] == []
    assert report["slow_request_count"] == 0
    assert report["max_latency_request"] is None


def test_analyze_logs_with_custom_slow_threshold():
    logs = [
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
        },
        {
            "request_id": "r001",
            "user": "alice",
            "model": "chat",
            "status": 200,
            "tokens": 100,
            "latency_ms": 850
        },
        {
            "request_id": "r003",
            "user": "carol",
            "model": "embedding",
            "status": 200,
            "tokens": 50,
            "latency_ms": -5
        }
    ]

    report = analyze_logs(logs, slow_threshold=400)

    assert report["slow_request_ids"] == ["r002"]
    assert report["slow_request_count"] == 1
    assert report["max_latency_request"] == {
        "request_id": "r002",
        "latency_ms": 500
    }

    report = analyze_logs(logs, slow_threshold=600)

    assert report["slow_request_ids"] == []
    assert report["slow_request_count"] == 0
    assert report["max_latency_request"] == {
        "request_id": "r002",
        "latency_ms": 500
    }
