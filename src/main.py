#!/usr/bin/env python3
"""
Main entry point for the Automated Crypto Trading Information System v223 Enhanced.
Paper-only informational signals with security gates.
"""

import argparse
from src.data.fetcher import DataFetcher
from src.strategies.btc import BTCStrategy
from src.strategies.eth import ETHStrategy
from src.strategies.alt import AltStrategy
from src.strategies.stable import StableStrategy
from src.strategies.defi import DeFiStrategy
from src.security.anomaly import AnomalyDetector
from src.security.validator import validate_asset_class, sanitize_symbol

def get_strategy(asset_class: str):
    strategies = {
        "BTC": BTCStrategy,
        "ETH": ETHStrategy,
        "ALT": AltStrategy,
        "STABLE": StableStrategy,
        "DEFI": DeFiStrategy,
    }
    cls = strategies.get(asset_class.upper())
    if not cls:
        raise ValueError(f"Unknown asset class: {asset_class}")
    return cls()

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v223 Enhanced")
    parser.add_argument("--asset", default="BTC", help="Asset class: BTC, ETH, ALT, STABLE, DEFI")
    parser.add_argument("--symbol", default=None, help="Specific symbol (optional, sanitized)")
    args = parser.parse_args()

    asset = args.asset.upper()
    if not validate_asset_class(asset):
        print(f"Invalid asset class: {asset}. Supported: BTC, ETH, ALT, STABLE, DEFI")
        return

    symbol = sanitize_symbol(args.symbol) if args.symbol else None

    fetcher = DataFetcher()
    detector = AnomalyDetector()
    strategy = get_strategy(asset)

    data = fetcher.fetch(asset, symbol)
    if detector.is_anomalous(data):
        print("ANOMALY DETECTED: Data feed may be unreliable or extreme. Signal suppressed for safety.")
        print(f"Raw data summary: { {k: data.get(k) for k in list(data)[:3]} }")
        return

    signal = strategy.generate_signal(data)
    print(f"Asset Class: {asset}")
    if symbol:
        print(f"Symbol: {symbol}")
    print(f"Signal: {signal['action']} (confidence: {signal['confidence']:.2f})")
    print(f"Reason: {signal['reason']}")
    print("---")
    print("Note: Informational only. No trading advice. DYOR.")

if __name__ == "__main__":
    main()
