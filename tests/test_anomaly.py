import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.anomaly import is_anomaly

def test_detects_high_temperature():
    assert is_anomaly(100, 1.0, 12.0) is True

def test_normal_data_not_anomaly():
    assert is_anomaly(50, 1.0, 12.0) is False
