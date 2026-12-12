from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import asyncio
import json
import random
import time

BASE = Path(__file__).parent
app = FastAPI(title="LivePulse MVP")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

@app.get("/")
async def home():
    return FileResponse(BASE / "static" / "index.html")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    event_id = 0
    try:
        while True:
            await asyncio.sleep(5)
            event_id += 1
            now_ms = int(time.time() * 1000)
            sport = random.choice(["Tennis", "Table tennis"])
            payload = {
                "id": event_id,
                "sport": sport,
                "event": random.choice([
                    "Point won", "Game update", "Set update", "Match status update"
                ]),
                "detail": "DEMO DATA — not a real sporting event",
                "source_event_time_ms": now_ms - random.randint(100, 900),
                "server_received_time_ms": now_ms,
                "demo": True
            }
            await websocket.send_text(json.dumps(payload))
    except WebSocketDisconnect:
        pass
