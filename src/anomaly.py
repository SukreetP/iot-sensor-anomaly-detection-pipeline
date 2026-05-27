def is_anomaly(temperature: float, vibration: float, voltage: float) -> bool:
    # Lightweight rules that are easy to explain in interviews.
    if temperature > 85 or temperature < -20:
        return True
    if vibration > 4.0:
        return True
    if voltage < 10.5 or voltage > 15.0:
        return True
    return False
