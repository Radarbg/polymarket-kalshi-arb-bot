# Polymarket vs Kalshi Arbitrage & Spread Monitor

Lightweight, zero-dependency Python monitor that compares live implied probabilities across **Polymarket** and **Kalshi**, highlights cross-venue spreads, and optionally sends Telegram alerts when combined Yes/No prices drop below `$0.99`.

## Features
- **Zero third-party dependencies** (Python 3.9+ standard library only)
- **Fast cross-venue matching** via live Polymarket Gamma + Kalshi open event feeds
- **Optional Telegram alerts** on guaranteed arbitrage spreads (`combinedYesNoCost < 0.99`)
- **Works with API key or x402 pay-per-call** (Base / Arbitrum / Polygon USDC)

## Quickstart

```bash
git clone https://github.com/Radarbg/polymarket-kalshi-arb-bot.git
cd polymarket-kalshi-arb-bot

# Run a single scan (uses free preview quota or your API key)
python3 bot.py --once
```

### Continuous Monitoring with Telegram Alerts

```bash
export RADAR_API_KEY="rk_your_key"          # Optional: instant key at https://radarbg.com/pay-usdc or /pricing
export MIN_SPREAD_PCT="5.0"
export POLL_INTERVAL_S="300"
export TELEGRAM_BOT_TOKEN="123456:ABC..."
export TELEGRAM_CHAT_ID="987654321"

python3 bot.py
```

## Example Output

```text
[23:45:12] Scanned 50 Polymarket + 120 Kalshi | 4 spreads >= 5.0%
  SPREAD 14.45% | Buy YES on polymarket / NO on kalshi | Combined=0.8555 | ...
```

## Running Tests

```bash
python3 -m unittest test_bot.py
```

## License

MIT — see [LICENSE](LICENSE).
