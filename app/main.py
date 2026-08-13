import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

APP_VERSION = os.getenv("APP_VERSION", "0.0.0-dev")
GIT_SHA = os.getenv("GIT_SHA", "local")

app = FastAPI(title="quoteapi")

QUOTES: dict[int, str] = {
    1: "Premature optimization is the root of all evil.",
    2: "Make it work, make it right, make it fast.",
}


class Quote(BaseModel):
    text: str


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": APP_VERSION, "sha": GIT_SHA}


@app.get("/quotes/{quote_id}")
def get_quote(quote_id: int):
    if quote_id not in QUOTES:
        raise HTTPException(status_code=404, detail="not found")
    return {"id": quote_id, "text": QUOTES[quote_id]}


@app.post("/quotes", status_code=201)
def create_quote(q: Quote):
    new_id = max(QUOTES) + 1 if QUOTES else 1
    QUOTES[new_id] = q.text
    return {"id": new_id, "text": q.text}