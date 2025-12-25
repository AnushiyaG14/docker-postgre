import os
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            return {"status": "ok", "db": "connected"}
    except OperationalError:
        return {"status": "error", "db": "not connected"}
