<div align="center">
  <strong>φ</strong>
  <h1>Nexus Trade Pro</h1>
  <p><em>AI-powered trading bot for Brazilian stock market (B3)</em></p>
  <p>
    <a href="https://github.com/elidadutra187/nexus-trade-pro">Repository</a> ·
    <a href="https://github.com/elidadutra187">GitHub Profile</a>
  </p>
</div>


## Positioning

This repository is part of the `φ` portfolio by [Élida Dutra](https://github.com/elidadutra187), focused on practical systems for e-commerce, automation, analytics, content generation and growth operations.

**Repository:** [elidadutra187/nexus-trade-pro](https://github.com/elidadutra187/nexus-trade-pro)  
**GitHub:** [https://github.com/elidadutra187](https://github.com/elidadutra187)  
**Purpose:** AI-powered trading bot for Brazilian stock market (B3)


> Bloomberg-style AI trading dashboard for the Brazilian stock market (B3)

## Overview

Nexus Trade Pro is an intelligent trading bot that combines technical analysis with machine learning to generate trading signals for Brazilian stocks. Built on FastMCP (Model Context Protocol), it provides a professional dashboard with real-time quotes, sentiment analysis, and automated trading capabilities.

This is an experimental research prototype. Training scripts include synthetic random outcomes; their statistics are not a validated historical backtest or evidence of trading profitability. The checked-in broker supports local PAPER simulation only. Live execution is disabled, including direct MT5 adapter calls and the `--live` CLI option.

## Stack

- **Backend:** Python 3.11+ with FastMCP server
- **Frontend:** Single-page HTML dashboard (vanilla JS)
- **Data Sources:** Yahoo Finance (free), brapi.dev (B3 real-time)
- **ML Framework:** Custom ensemble with walk-forward validation
- **APIs:** Tavily AI (news sentiment), WhatsApp (alerts)

## Features

- **20+ MCP Tools** for technical analysis
- **70+ Brazilian Assets** monitored (stocks, ETFs, REITs)
- **Multi-Timeframe Analysis** (1H, 4H, Daily)
- **Advanced Indicators:** RSI, MACD, Bollinger Bands, ADX, Stochastic, VWAP, OBV, ATR
- **Ensemble Model** with 5 optimization strategies
- **Risk Manager** with drawdown control, position sizing, circuit breaker
- **Professional Dashboard** with real-time charts and trade history
- **Paper Trading Mode** for safe strategy testing

## Quick Start

```bash
# Clone the repository
git clone https://github.com/elidadutra187/nexus-trade-pro.git
cd nexus-trade-pro

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Start the server
python core/server_fastmcp.py

# Open dashboard in browser
# Navigate to dashboard/nexus_trade_pro.html
```

## Project Structure

```
nexus-trade-pro/
├── core/
│   ├── server_fastmcp.py    # FastMCP server (20+ tools)
│   ├── data_providers.py    # Yahoo Finance + brapi.dev
│   ├── multi_timeframe.py   # MTF analysis
│   ├── advanced_filters.py  # Liquidity, regime, timing
│   ├── ensemble_model.py    # ML with GA, SA, PSO
│   └── risk_manager.py      # Risk control system
├── dashboard/
│   └── nexus_trade_pro.html # Web interface
├── training/
│   ├── train_bot.py         # Standard training
│   ├── train_turbo.py       # TURBO training v3.0
│   └── train_conservative.py
├── scripts/
│   └── *.bat                # Windows automation
├── docs/
│   └── *.md                 # Documentation
├── .env.example             # Environment template
└── requirements.txt
```

## Architecture

```mermaid
graph TD
    A[Dashboard HTML] -->|HTTP| B[FastMCP Server]
    B --> C[Data Providers]
    C --> D[Yahoo Finance]
    C --> E[brapi.dev]
    B --> F[Technical Analysis]
    F --> G[Multi-Timeframe]
    F --> H[Indicators]
    B --> I[Ensemble Model]
    I --> J[Genetic Algorithm]
    I --> K[Simulated Annealing]
    I --> L[Particle Swarm]
    B --> M[Risk Manager]
    M --> N[Position Sizing]
    M --> O[Circuit Breaker]
    B --> P[Sentiment Analysis]
    P --> Q[Tavily AI]
```

## MCP Tools Available

| Tool | Description |
|------|-------------|
| `get_quote` | Real-time quote with indicators |
| `get_history` | Historical OHLCV data |
| `analyze_stock` | Full technical analysis |
| `get_signals` | Trading signals with confidence |
| `scan_market` | Market scanner with filters |
| `get_news` | News and sentiment |
| `calculate_position` | Risk-adjusted position size |
| `check_risk` | Risk manager status |
| `train_model` | Train ML ensemble |
| `get_portfolio` | Portfolio summary |

## Use Cases

- **Algorithmic Trading:** Automated signal generation for Brazilian stocks
- **Market Research:** Technical analysis with multiple timeframes
- **Risk Management:** Position sizing and drawdown control
- **Strategy experiments:** Simplified local paper trading; execution realism is not established
- **Learning:** Understanding ML-based trading systems

## Simulation boundaries and reproducibility

`TRADING_MODE=PAPER` is the only accepted broker mode. REAL, DEMO and unknown
values fail closed. There is no environment flag that enables live orders in
this version. The legacy MT5 class remains as a disabled compatibility stub.

The local broker is long-only: buys reserve cash, partial sales settle only the
requested quantity from the first open lot, and closing uses the lot's current
simulation price. Equity includes remaining marked positions. Shorting,
financing, corporate actions, fees, taxes, slippage and exchange matching are
not modeled. Old logs produced with the earlier double-counted sale proceeds
must not be compared to the corrected accounting.

`training/train_bot.py` uses random synthetic volatility, noise and an assumed
accuracy bonus. Other training variants also need their individual data lineage
reviewed. Previously displayed win rate, profit factor and Sharpe figures were
removed because no reproducible, point-in-time historical dataset and independent
out-of-sample evaluation establish them. Live quotes in a forward simulation do
not validate an old training result. Provider timestamps, missing candles,
survivorship bias, splits/dividends and look-ahead leakage remain research tasks.

The risk manager is an experimental heuristic, not a certified control over
cash, broker lots, live positions or settlement. No production broker connection
or order was used during the safety tests. Before any future live integration,
redesign order authorization, broker volume units, reconciliation and emergency
controls and validate them in an isolated provider sandbox.

Run the offline boundary and accounting tests:

```bash
python -m unittest discover -s tests -v
```

These tests cover simulation defaults, invalid modes, blocked MT5 calls, partial
settlement and invalid orders. They do not certify the prediction model or all
legacy training tools. Market-data and research API calls may incur provider
usage; do not launch long-running scans merely to run this test suite.

## Roadmap

- [ ] Real-time WebSocket updates
- [ ] BTG Pactual broker integration
- [ ] Mobile-responsive dashboard
- [ ] Telegram bot integration
- [ ] Options trading support
- [ ] Cryptocurrency module

## Author

**Élida Dutra**
Growth Engineer | E-commerce | AI Marketing Automation

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/elidadutra)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elidadutra)

## License

MIT

---

<p align="center">
  <strong>φ</strong><br>
  <em>Building intelligent systems at the intersection of marketing, data, and AI</em>
</p>

<div align="center">
  <strong>φ</strong>
  <br />
  <sub>Built and maintained by <a href="https://github.com/elidadutra187">Élida Dutra</a>.</sub>
</div>

