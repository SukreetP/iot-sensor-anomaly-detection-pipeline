from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel, Field
from .anomaly import is_anomaly
from .database import insert_record, fetch_recent, init_db

app = FastAPI(title='IoT Sensor Anomaly Detection Pipeline')
init_db()

class Telemetry(BaseModel):
    device_id: str = Field(example='engine-sensor-01')
    temperature: float
    vibration: float
    voltage: float

@app.post('/telemetry')
def ingest(data: Telemetry):
    record = data.model_dump()
    record['timestamp'] = datetime.utcnow().isoformat()
    record['is_anomaly'] = is_anomaly(data.temperature, data.vibration, data.voltage)
    insert_record(record)
    return {'status': 'stored', 'is_anomaly': record['is_anomaly']}

@app.get('/telemetry/recent')
def recent(limit: int = 20):
    return fetch_recent(limit)
