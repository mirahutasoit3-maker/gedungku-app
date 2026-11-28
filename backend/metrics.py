"""Metrics Prometheus untuk GedungKu (mendukung beberapa worker Gunicorn)."""
import os
import time

MULTI = os.environ.get("PROMETHEUS_MULTIPROC_DIR")
if MULTI:
    os.makedirs(MULTI, exist_ok=True)  # harus ada sebelum metric dibuat

from flask import Response, g, request
from prometheus_client import (CONTENT_TYPE_LATEST, REGISTRY, CollectorRegistry,
                               Counter, Histogram, generate_latest, multiprocess)

REQUESTS = Counter("gedungku_http_requests_total", "Jumlah request HTTP",
                   ["method", "endpoint", "status"])
LATENCY = Histogram("gedungku_http_request_duration_seconds", "Durasi request HTTP",
                    ["endpoint"])
ABAIKAN = ("/metrics", "/api/health", "/api/ready")


def pasang_metrics(app):
    @app.before_request
    def _mulai():
        g.t0 = time.perf_counter()

    @app.after_request
    def _catat(resp):
        if request.path not in ABAIKAN:
            # pakai pola rute (/api/gedung/<int:gid>) agar jumlah label tetap kecil
            ep = request.url_rule.rule if request.url_rule else "tidak_dikenal"
            REQUESTS.labels(request.method, ep, resp.status_code).inc()
            if "t0" in g:
                LATENCY.labels(ep).observe(time.perf_counter() - g.t0)
        return resp

    @app.get("/metrics")
    def metrics():
        registry = REGISTRY
        if MULTI:
            registry = CollectorRegistry()
            multiprocess.MultiProcessCollector(registry)
        return Response(generate_latest(registry), content_type=CONTENT_TYPE_LATEST)