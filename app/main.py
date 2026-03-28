"""
KBC Technologies Cloud-Native Platform API
Demonstrates cloud-native microservice patterns on GCP GKE
"""

import os
import time
import logging
import json
from datetime import datetime

from flask import Flask, jsonify, request, Response
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# ─── Prometheus Metrics ────────────────────────────────────────────────────────
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status_code"],
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["method", "endpoint"],
    buckets=[0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0],
)
ACTIVE_CONNECTIONS = Gauge(
    "active_connections",
    "Currently active HTTP connections",
)
DB_QUERY_DURATION = Histogram(
    "db_query_duration_seconds",
    "Database query latency",
    ["query_type"],
)

# ─── Application State ────────────────────────────────────────────────────────
START_TIME = datetime.utcnow()
DB_CONNECTED = False


def get_db_connection_status() -> bool:
    """Check if database connection is available (simulated)."""
    db_url = os.getenv("DATABASE_URL", "")
    return bool(db_url)


@app.before_request
def before_request():
    request.start_time = time.time()
    ACTIVE_CONNECTIONS.inc()


@app.after_request
def after_request(response):
    duration = time.time() - request.start_time
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.path,
        status_code=response.status_code,
    ).inc()
    REQUEST_LATENCY.labels(
        method=request.method,
        endpoint=request.path,
    ).observe(duration)
    ACTIVE_CONNECTIONS.dec()

    response.headers["X-Request-ID"] = request.headers.get("X-Request-ID", "unknown")
    response.headers["X-Response-Time"] = f"{duration:.4f}s"
    return response


# ─── Health Endpoints ─────────────────────────────────────────────────────────

@app.route("/health/live", methods=["GET"])
def liveness():
    """Kubernetes liveness probe endpoint."""
    return jsonify({"status": "alive", "timestamp": datetime.utcnow().isoformat()}), 200


@app.route("/health/ready", methods=["GET"])
def readiness():
    """Kubernetes readiness probe endpoint."""
    db_ok = get_db_connection_status()
    if db_ok:
        return jsonify({
            "status": "ready",
            "database": "connected",
            "timestamp": datetime.utcnow().isoformat(),
        }), 200
    return jsonify({
        "status": "not_ready",
        "database": "disconnected",
        "timestamp": datetime.utcnow().isoformat(),
    }), 503


@app.route("/health/startup", methods=["GET"])
def startup():
    """Kubernetes startup probe endpoint."""
    uptime = (datetime.utcnow() - START_TIME).total_seconds()
    return jsonify({
        "status": "started",
        "uptime_seconds": uptime,
        "environment": os.getenv("ENVIRONMENT", "unknown"),
    }), 200


# ─── Metrics Endpoint ─────────────────────────────────────────────────────────

@app.route("/metrics", methods=["GET"])
def metrics():
    """Prometheus metrics endpoint."""
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


# ─── API Endpoints ────────────────────────────────────────────────────────────

@app.route("/", methods=["GET"])
def index():
    """Root endpoint."""
    return jsonify({
        "service": "kbc-platform-api",
        "version": "1.0.0",
        "environment": os.getenv("ENVIRONMENT", "unknown"),
        "description": "KBC Technologies Cloud-Native Platform on GCP GKE",
    }), 200


@app.route("/api/v1/platform/info", methods=["GET"])
def platform_info():
    """Returns platform metadata."""
    return jsonify({
        "platform": "GCP GKE",
        "region": os.getenv("REGION", "europe-west2"),
        "cluster": os.getenv("CLUSTER_NAME", "kbc-gke-cluster"),
        "namespace": os.getenv("POD_NAMESPACE", "kbc-platform"),
        "pod_name": os.getenv("POD_NAME", "unknown"),
        "node_name": os.getenv("NODE_NAME", "unknown"),
        "features": {
            "istio_mesh": True,
            "argocd_gitops": True,
            "terraform_iac": True,
            "workload_identity": True,
            "secret_manager": True,
            "cloud_sql": True,
            "prometheus_monitoring": True,
            "datadog_apm": True,
        },
    }), 200


@app.route("/api/v1/platform/status", methods=["GET"])
def platform_status():
    """Returns platform health status."""
    uptime = (datetime.utcnow() - START_TIME).total_seconds()
    return jsonify({
        "status": "operational",
        "uptime_seconds": round(uptime, 2),
        "started_at": START_TIME.isoformat(),
        "components": {
            "api": "healthy",
            "database": "connected" if get_db_connection_status() else "disconnected",
            "secret_manager": "accessible",
            "metrics": "active",
        },
    }), 200


@app.route("/api/v1/items", methods=["GET"])
def list_items():
    """List items (simulated database query)."""
    with DB_QUERY_DURATION.labels(query_type="SELECT").time():
        items = [
            {"id": 1, "name": "GKE Cluster", "type": "compute", "status": "active"},
            {"id": 2, "name": "Cloud SQL", "type": "database", "status": "active"},
            {"id": 3, "name": "Secret Manager", "type": "security", "status": "active"},
            {"id": 4, "name": "Artifact Registry", "type": "registry", "status": "active"},
        ]
    return jsonify({"items": items, "count": len(items)}), 200


@app.route("/api/v1/items/<int:item_id>", methods=["GET"])
def get_item(item_id: int):
    """Get a specific item by ID."""
    items = {
        1: {"id": 1, "name": "GKE Cluster", "type": "compute", "status": "active"},
        2: {"id": 2, "name": "Cloud SQL", "type": "database", "status": "active"},
    }
    item = items.get(item_id)
    if not item:
        return jsonify({"error": "Item not found", "item_id": item_id}), 404
    return jsonify(item), 200


@app.route("/api/v1/items", methods=["POST"])
def create_item():
    """Create a new item."""
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "name is required"}), 400

    new_item = {
        "id": 100,
        "name": data["name"],
        "type": data.get("type", "unknown"),
        "status": "active",
        "created_at": datetime.utcnow().isoformat(),
    }
    logger.info("Created new item: %s", json.dumps(new_item))
    return jsonify(new_item), 201


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found", "path": request.path}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.error("Internal server error: %s", str(error))
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    debug = os.getenv("ENVIRONMENT", "production") != "production"
    logger.info("Starting KBC Platform API on port %d", port)
    app.run(host="0.0.0.0", port=port, debug=debug)
