import random
import time
import requests

URL = 'http://127.0.0.1:8000/telemetry'

def generate_payload(i):
    anomaly = i % 15 == 0
    return {
        'device_id': 'aircraft-engine-sensor-01',
        'temperature': random.uniform(90, 105) if anomaly else random.uniform(35, 70),
        'vibration': random.uniform(4.5, 6.0) if anomaly else random.uniform(0.5, 2.5),
        'voltage': random.uniform(9.0, 10.2) if anomaly else random.uniform(11.8, 13.2),
    }

if __name__ == '__main__':
    for i in range(50):
        payload = generate_payload(i)
        response = requests.post(URL, json=payload, timeout=5)
        print(response.json())
        time.sleep(0.3)
