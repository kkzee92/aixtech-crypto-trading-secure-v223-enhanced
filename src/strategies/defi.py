"""DeFi token strategy: liquidity and volume-based signals with risk flags."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class DeFiStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)

        high_volume = volume > 5e7  # rough threshold
        if change > 8.0 and high_volume:
            action = "LONG_BIAS"
            conf = 0.62
            reason = "Volume-supported momentum in DeFi token"
        elif change < -8.0:
            action = "CAUTION"
            conf = 0.70
            reason = "Sharp decline - protocol/liquidity risk flag"
        else:
            action = "NEUTRAL"
            conf = 0.50
            reason = "DeFi liquidity/volume confluence monitoring"
        return {"action": action, "confidence": conf, "reason": reason}
