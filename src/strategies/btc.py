"""BTC strategy: multi-factor adaptive trend following with volume confirmation."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class BTCStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        price = data.get("price", 0)

        # Multi-factor: momentum + volume proxy
        strong_up = change > 5.0 and volume > 1e9  # rough volume threshold
        moderate_up = change > 2.5
        strong_down = change < -5.0
        moderate_down = change < -2.5

        if strong_up:
            action = "LONG_BIAS"
            conf = 0.78
            reason = "Strong positive momentum with volume confirmation (multi-horizon proxy)"
        elif moderate_up:
            action = "LONG_BIAS"
            conf = 0.65
            reason = "Positive 24h momentum"
        elif strong_down:
            action = "SHORT_BIAS"
            conf = 0.72
            reason = "Strong negative momentum"
        elif moderate_down:
            action = "SHORT_BIAS"
            conf = 0.60
            reason = "Negative momentum"
        else:
            action = "NEUTRAL"
            conf = 0.52
            reason = "Range-bound / low conviction"

        return {"action": action, "confidence": conf, "reason": reason}
