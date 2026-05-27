# IoT Sensor Anomaly Detection Pipeline

A production-style Python project that simulates embedded sensor telemetry, streams it into an API, stores it in SQLite, and detects anomalies using a lightweight statistical model.

## Features
- Simulated sensor device
- FastAPI ingestion endpoint
- SQLite storage
- Z-score anomaly detection
- Docker-ready structure
- Unit tests

## Tech Stack
Python, FastAPI, SQLite, Pandas, Pytest, Docker

## Quick Start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api:app --reload
```

In another terminal:
```bash
python src/sensor_simulator.py
```

API docs: `http://127.0.0.1:8000/docs`
