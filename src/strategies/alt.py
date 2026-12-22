"""Altcoin strategy: mean-reversion with volatility regime filters."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class AltStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        abs_change = abs(change)

        if abs_change > 12.0:
            # Extreme move → mean reversion bias
            action = "MEAN_REVERSION_BIAS" if change > 0 else "RECOVERY_BIAS"
            conf = 0.58
            reason = "High volatility regime - mean reversion candidate (high risk)"
        elif abs_change > 6.0:
            action = "NEUTRAL"
            conf = 0.48
            reason = "Elevated volatility - reduced conviction"
        else:
            action = "NEUTRAL"
            conf = 0.45
            reason = "Altcoin mean-reversion / correlation monitoring"
        return {"action": action, "confidence": conf, "reason": reason}
