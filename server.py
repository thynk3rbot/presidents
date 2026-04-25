"""Presidential Research — FastAPI app.

Routes:
  GET  /                  — search UI
  POST /api/search        — RAG query via Annie us_presidents domain
  GET  /api/annotations   — list all annotations
  POST /api/annotations   — save annotation
  DELETE /api/annotations/{id} — delete annotation
  GET  /api/export        — download all annotations as JSON
"""
from __future__ import annotations

import json
import os
import sqlite3
import time
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import license as _lic

ANNIE_URL = os.getenv("ANNIE_URL", "http://localhost:8403")
DOMAIN = "us_presidents"
DB_PATH = Path(os.getenv("DB_PATH", "/var/lib/presidents/annotations.db"))


def _get_db() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE IF NOT EXISTS annotations (
            id TEXT PRIMARY KEY,
            doc_id TEXT,
            source TEXT,
            selected_text TEXT,
            note TEXT,
            created_at REAL
        )
    """)
    conn.commit()
    return conn


@asynccontextmanager
async def lifespan(app: FastAPI):
    _get_db().close()
    yield


app = FastAPI(title="Presidential Research", lifespan=lifespan)

_static = Path(__file__).parent / "static"
if _static.exists():
    app.mount("/static", StaticFiles(directory=str(_static)), name="static")


# ── Models ────────────────────────────────────────────────────────────────────

class SearchRequest(BaseModel):
    question: str

class AnnotationRequest(BaseModel):
    doc_id: str
    source: str
    selected_text: str
    note: str = ""


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/")
async def index():
    return FileResponse(str(Path(__file__).parent / "static" / "index.html"))


@app.get("/api/license")
async def license_status():
    return _lic.status()


@app.post("/api/search")
async def search(req: SearchRequest):
    lic = _lic.status()
    if lic["expired"]:
        raise HTTPException(402, "License expired. Contact your administrator.")
    if not req.question.strip():
        raise HTTPException(400, "question required")
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                f"{ANNIE_URL}/api/kb/query",
                json={"question": req.question, "domain": DOMAIN},
            )
            resp.raise_for_status()
            data = resp.json()
            return {
                "answer": data.get("answer", ""),
                "sources": data.get("sources", []),
                "domain": DOMAIN,
            }
    except httpx.HTTPError as e:
        raise HTTPException(502, f"Annie error: {e}")


@app.get("/api/annotations")
async def list_annotations():
    conn = _get_db()
    try:
        rows = conn.execute(
            "SELECT * FROM annotations ORDER BY created_at DESC"
        ).fetchall()
        return {"annotations": [dict(r) for r in rows]}
    finally:
        conn.close()


@app.post("/api/annotations")
async def save_annotation(req: AnnotationRequest):
    ann_id = str(uuid.uuid4())
    conn = _get_db()
    try:
        conn.execute(
            "INSERT INTO annotations VALUES (?,?,?,?,?,?)",
            (ann_id, req.doc_id, req.source, req.selected_text, req.note, time.time()),
        )
        conn.commit()
        return {"id": ann_id, "ok": True}
    finally:
        conn.close()


@app.delete("/api/annotations/{ann_id}")
async def delete_annotation(ann_id: str):
    conn = _get_db()
    try:
        conn.execute("DELETE FROM annotations WHERE id=?", (ann_id,))
        conn.commit()
        return {"ok": True}
    finally:
        conn.close()


@app.get("/api/export")
async def export_annotations():
    conn = _get_db()
    try:
        rows = conn.execute(
            "SELECT * FROM annotations ORDER BY created_at"
        ).fetchall()
        data = json.dumps([dict(r) for r in rows], indent=2)
        return Response(
            content=data,
            media_type="application/json",
            headers={"Content-Disposition": "attachment; filename=annotations.json"},
        )
    finally:
        conn.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8420")))
