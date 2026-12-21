import os
import time
from fastapi import FastAPI
from fastapi import Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

import json
import logging
import sys

from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    stream=sys.stdout,
)

logger = logging.getLogger(__name__)

app = FastAPI(title="Kuber Demo Dashboard")

STATIC_DIR = Path(__file__).parent / "static"

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


START_TIME = time.monotonic()

APP_VERSION = os.getenv("APP_VERSION", "local")
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")
POD_NAME = os.getenv("POD_NAME", "local")
NODE_NAME = os.getenv("NODE_NAME", "local")
REQUEST_COUNT = Counter(
    "demo_requests_total",
    "Total number of requests to the info endpoint",
)

@app.get("/health")
async def health():
    return {"status": "oK"}

@app.get("/ready")
async def ready():
    return {"status": "ready"}

@app.get("/api/info")
async def info():
    REQUEST_COUNT.inc()
    logger.info(
        json.dumps({
            "event": "info_requested",
            "level": "INFO",
            "version": APP_VERSION,
            "environment": ENVIRONMENT,
            "pod": POD_NAME,
            "node": NODE_NAME,
            "uptime": START_TIME,
        })
    )

    return {
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "pod": POD_NAME,
        "node": NODE_NAME,
        "uptime": START_TIME,
    }

@app.get("/metrics")
async def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )

@app.get("/")
async def home():
    return FileResponse(STATIC_DIR / "index.html")