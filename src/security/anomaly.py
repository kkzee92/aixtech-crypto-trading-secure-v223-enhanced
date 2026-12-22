"""Enhanced anomaly detection for data feeds under zero-trust model."""

from typing import Dict, Any

class AnomalyDetector:
    def __init__(self, extreme_threshold: float = 40.0):
        self.extreme_threshold = extreme_threshold

    def is_anomalous(self, data: Dict[str, Any]) -> bool:
        if not data or "error" in data:
            return True
        price = data.get("price", 0)
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)

        if price <= 0:
            return True
        if abs(change) > self.extreme_threshold:
            return True
        # Volume zero for liquid assets is suspicious (basic check)
        if volume == 0 and price > 1:
            return True
        return False
