import os
import random
import time

from flask import Flask, Response, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "v1")
ERROR_RATE = float(os.getenv("ERROR_RATE", "0"))  # 0.0 to 1.0, used for failure tests
DELAY_MS = int(os.getenv("DELAY_MS", "0"))        # artificial latency, used for failure tests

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
    return jsonify(status="ok", service="payments-api", version=VERSION)


@app.route("/pay", methods=["POST", "GET"])
def pay():
    if DELAY_MS:
        time.sleep(DELAY_MS / 1000)
    if random.random() < ERROR_RATE:
        return jsonify(error="payment failed", version=VERSION), 500
    return jsonify(status="paid", version=VERSION)


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
