"""RutaSur Tracking: API de rastreo de envíos de RutaSur Courier (caso ficticio)."""

import json
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI(title="RutaSur Tracking")

RUTA_DATOS = Path(__file__).parent / "datos" / "envios.json"
ENVIOS = json.loads(RUTA_DATOS.read_text(encoding="utf-8"))


@app.get("/health")
def health():
    return {"estado": "ok"}


@app.get("/envios/{codigo}")
def consultar_envio(codigo: str):
    envio = ENVIOS.get(codigo.strip().upper())
    if envio is None:
        raise HTTPException(status_code=404, detail="Not Found")
    return envio
