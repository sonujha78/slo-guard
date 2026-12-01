import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import app  # noqa: E402


def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_metrics():
    client = app.test_client()
    r = client.get("/metrics")
    assert r.status_code == 200
    assert b"http_requests_total" in r.data or b"python_info" in r.data
