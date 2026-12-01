import os
import time

import requests
from flask import Flask, Response, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "v1")
ORDERS_URL = os.getenv("ORDERS_URL", "http://localhost:8081")

REQUESTS = Counter("http_requests_total", "Total HTTP requests", ["method", "path", "status"])
LATENCY = Histogram("http_request_duration_seconds", "Request latency in seconds", ["path"])


@app.before_request
def start_timer():
    request.start_time = time.time()


@app.after_request
def record_metrics(resp):
    if request.path != "/metrics":
        LATENCY.labels(request.path).observe(time.time() - request.start_time)
        REQUESTS.labels(request.method, request.path, resp.status_code).inc()
    return resp


@app.route("/health")
def health():
    return jsonify(status="ok", service="frontend", version=VERSION)


@app.route("/")
def index():
    try:
        r = requests.get(f"{ORDERS_URL}/order", timeout=3)
    except requests.RequestException:
        return jsonify(error="orders unreachable", version=VERSION), 502
    if r.status_code != 200:
        return jsonify(error="order failed", version=VERSION), 502
    return jsonify(service="frontend", order=r.json(), version=VERSION)


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
