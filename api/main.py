import os
import socket
from fastapi import FastAPI, HTTPException
import redis

app = FastAPI(title="InfraForge Service")

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


def get_redis_client() -> redis.Redis:
    return redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True, socket_connect_timeout=2)


@app.get("/health")
def health():
    try:
        client = get_redis_client()
        client.ping()
        return {"status": "ok", "redis": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Redis unavailable: {exc}")


@app.get("/")
def index():
    client = get_redis_client()
    hits = client.incr("visit_count")
    return {
        "service": "InfraForge API",
        "version": APP_VERSION,
        "hostname": socket.gethostname(),
        "total_hits": hits,
    }