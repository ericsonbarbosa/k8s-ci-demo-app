import os
import socket

from fastapi import FastAPI

app = FastAPI(title="k8s-ci-demo-app")


@app.get("/")
def read_root() -> dict[str, str]:
    """Return basic application metadata and pod hostname."""
    return {
        "app": "k8s-ci-demo-app",
        "version": os.getenv("APP_VERSION", "dev"),
        "commit_sha": os.getenv("COMMIT_SHA", "local"),
        "hostname": socket.gethostname(),
        "status": "ok",
    }


@app.get("/healthz")
def healthz() -> dict[str, str]:
    """Healthcheck endpoint for Kubernetes probes."""
    return {"status": "healthy"}
