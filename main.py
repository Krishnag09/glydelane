from datetime import datetime, timezone
from fastapi import FastAPI
import time

from app.api.auth import router as auth_router

from app.db import engine, Base
from app.models import user  # ensures the model is registered

Base.metadata.create_all(bind=engine)

app = FastAPI()
start_time = time.time()

app.include_router(auth_router)

@app.get("/")
def root():
    return {
        "message": "Glydelane API",
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "uptime_seconds": round(time.time() - start_time, 1)
    }

