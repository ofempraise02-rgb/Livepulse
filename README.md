# LivePulse MVP

A small FastAPI website prototype for monitoring tennis and table-tennis event messages.

## Important
The current event stream is **simulated demo data**. It is not connected to a live sports data provider. The displayed timestamp difference is a demonstration measurement, not a verified real-world feed latency.

## Run locally
1. Install Python 3.10 or newer.
2. In this folder, run: `pip install -r requirements.txt`
3. Run: `uvicorn app:app --host 0.0.0.0 --port 8000`
4. Open `http://localhost:8000`.

## Files
- `app.py`: FastAPI app and demo WebSocket stream.
- `static/index.html`: browser dashboard.
- `requirements.txt`: Python dependencies.

A real feed requires an authorized provider account and its documented API credentials. Do not put provider API keys in browser code or commit them to GitHub.
