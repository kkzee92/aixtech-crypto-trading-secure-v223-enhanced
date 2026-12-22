"""Stablecoin strategy: depeg detection and peg stability monitoring."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class StableStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        price = data.get("price", 1.0)
        deviation = abs(price - 1.0)

        if deviation > 0.02:
            action = "DEPEG_ALERT"
            conf = 0.95
            reason = f"Potential depeg detected (price: {price:.4f}, deviation: {deviation:.2%})"
        elif deviation > 0.005:
            action = "MONITOR_CLOSELY"
            conf = 0.85
            reason = "Minor peg deviation - watch for further drift"
        else:
            action = "STABLE"
            conf = 0.92
            reason = "Peg stable within normal bounds"
        return {"action": action, "confidence": conf, "reason": reason}
