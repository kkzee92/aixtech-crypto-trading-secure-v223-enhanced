"""Basic unit tests for validation and strategy interfaces."""

from src.security.validator import validate_asset_class, sanitize_symbol
from src.security.anomaly import AnomalyDetector

def test_asset_validation():
    assert validate_asset_class("BTC")
    assert validate_asset_class("eth")
    assert not validate_asset_class("INVALID")

def test_sanitize():
    assert sanitize_symbol("btc-usd!") == "BTCUSD"
    assert sanitize_symbol(None) == ""

def test_anomaly():
    detector = AnomalyDetector()
    assert detector.is_anomalous({"error": "fail"})
    assert detector.is_anomalous({"price": 0, "change_24h": 0})
    assert not detector.is_anomalous({"price": 60000, "change_24h": 1.5, "volume_24h": 1e10})

if __name__ == "__main__":
    test_asset_validation()
    test_sanitize()
    test_anomaly()
    print("All basic tests passed.")
