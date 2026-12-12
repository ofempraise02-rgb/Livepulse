
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import asyncio
import json
import random
import time
import os

BASE = Path(__file__).parent
app = FastAPI(title="LivePulse MVP")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


@app.get("/")
async def home():
    return FileResponse(BASE / "static" / "index.html")


@app.get("/api/tennis/live")
async def live_tennis():
    api_key = os.getenv("LIVETENNISAPI_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="Tennis API key is not configured")

    def fetch_matches():
        request = Request(
            "https://api.livetennisapi.com/api/public/v1/matches?status=live",
            headers={"X-API-Key": api_key}
        )
        with urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8"))

    try:
        return await asyncio.to_thread(fetch_matches)
    except HTTPError as error:
        raise HTTPException(
            status_code=502,
            detail=f"Tennis provider returned HTTP {error.code}"
        )
    except (URLError, TimeoutError):
        raise HTTPException(status_code=502, detail="Tennis provider is unavailable")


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
