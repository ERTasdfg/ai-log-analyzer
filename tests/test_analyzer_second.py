from src.analyzer import analyze_logs


def test_analyze_logs_handles_special_requests():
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