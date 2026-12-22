# Automated Cryptocurrency Trading Information System v223 Enhanced

**Paper-only / Educational / Research-oriented system. No live trading.**

Enhanced automated cryptocurrency trading *information* system featuring:
- Strengthened zero-trust cyber and data security architecture
- Multi-factor adaptive trading strategies tailored per asset class
- Advanced anomaly detection and input validation
- Improved data fetching with retries and error resilience

**No real order placement, no withdrawals, no API keys required for basic operation.** All outputs are informational signals only.

Builds upon v222 and prior research frameworks.

## Key Enhancements in v223

- Multi-factor strategies using price change, volume proxies, and relative strength approximations
- Stronger anomaly detection (extreme moves, data integrity)
- Input sanitization and asset class validation
- Circuit-breaker style error handling in data layer
- Expanded documentation on security principles
- Modular design supporting future indicator libraries (RSI, MA, MACD proxies)

## Asset Class Strategies

- **BTC**: Multi-horizon trend following with volume confirmation and momentum filters
- **ETH**: Momentum plus relative strength approximation vs majors
- **Altcoins**: Mean-reversion with volatility regime filters and correlation awareness
- **Stablecoins**: Depeg detection, peg stability, and yield monitoring signals
- **DeFi tokens**: Liquidity/volume confluence with protocol risk flags

## Security Architecture

See `src/security/README.md` for details. Core principles:
- Zero-trust for all external data
- Least privilege modular components
- No hardcoded secrets
- Anomaly flagging before signal generation
- Audit-friendly structured outputs

## Structure

```
/
├── src/
│   ├── security/
│   │   ├── validator.py
│   │   ├── anomaly.py
│   │   └── README.md
│   ├── strategies/
│   │   ├── base.py
│   │   ├── btc.py
│   │   ├── eth.py
│   │   ├── alt.py
│   │   ├── stable.py
│   │   └── defi.py
│   ├── data/
│   │   └── fetcher.py
│   └── main.py
├── config/
│   └── settings.example.yaml
├── tests/
│   └── test_basic.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Setup & Usage

```bash
pip install -r requirements.txt
python -m src.main --asset BTC
python -m src.main --asset ETH --symbol ethereum
```

## Disclaimer

This is for educational and research purposes only. Cryptocurrency trading involves substantial risk of loss. This system does not provide financial advice or trading recommendations. Past performance is not indicative of future results. Always conduct your own research (DYOR) and consult professionals. The authors are not liable for any losses.

Inspired by secure software engineering practices and AI-agent harness patterns.
