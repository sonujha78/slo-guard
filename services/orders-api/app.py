import os
import time

import requests
from flask import Flask, Response, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "v1")
PAYMENTS_URL = os.getenv("PAYMENTS_URL", "http://localhost:8082")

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
    return jsonify(status="ok", service="orders-api", version=VERSION)


@app.route("/order", methods=["POST", "GET"])
def order():
    try:
        r = requests.get(f"{PAYMENTS_URL}/pay", timeout=2)
    except requests.RequestException:
        return jsonify(error="payments unreachable", version=VERSION), 502
    if r.status_code != 200:
        return jsonify(error="payment failed", version=VERSION), 502
    return jsonify(status="order placed", payment=r.json(), version=VERSION)


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
