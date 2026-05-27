import sqlite3
from pathlib import Path

DB_PATH = Path('sensor_data.db')

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            temperature REAL NOT NULL,
            vibration REAL NOT NULL,
            voltage REAL NOT NULL,
            is_anomaly INTEGER NOT NULL
        )
        """)

def insert_record(record: dict):
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
        INSERT INTO telemetry(device_id, timestamp, temperature, vibration, voltage, is_anomaly)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (record['device_id'], record['timestamp'], record['temperature'], record['vibration'], record['voltage'], int(record['is_anomaly'])))

def fetch_recent(limit=100):
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute('SELECT device_id, timestamp, temperature, vibration, voltage, is_anomaly FROM telemetry ORDER BY id DESC LIMIT ?', (limit,)).fetchall()
    return [dict(zip(['device_id','timestamp','temperature','vibration','voltage','is_anomaly'], row)) for row in rows]
