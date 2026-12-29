import logging

import psycopg
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from app.db import get_db

logger = logging.getLogger(__name__)

app = FastAPI(title="Never Go Broker API")


@app.exception_handler(psycopg.OperationalError)
def database_unavailable(request: Request, error: psycopg.OperationalError) -> JSONResponse:
    logger.error("Database unavailable: %s", error)
    return JSONResponse(status_code=503, content={"detail": "Database unavailable"})


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/health/db")
def database_health(db: psycopg.Connection = Depends(get_db)) -> dict[str, str]:
    db.execute("select 1")
    return {"status": "ok"}
