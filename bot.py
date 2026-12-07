#!/usr/bin/env python3
"""Polymarket vs Kalshi Live Arbitrage & Spread Alert Bot (Zero Dependencies).

Polls Radar's x402 / v1 API (https://radarbg.com/x402/polymarket-kalshi-arb-scanner)
and prints / sends Telegram alerts whenever a cross-venue spread exceeds MIN_SPREAD_PCT.

Works in 2 modes:
  1. API Key mode (instant $10/$29/$99 MetaMask USDC packs at https://radarbg.com/pay-usdc):
       RADAR_API_KEY=rk_... python3 bot.py
  2. Pure x402 mode (Node/Python @x402/fetch paying $0.01 USDC on Base/Arbitrum/Polygon per call)
"""
import json
import os
import sys
import time
import urllib.request

API_KEY = os.getenv("RADAR_API_KEY", "").strip()
QUERY = os.getenv("ARB_QUERY", "").strip()
MIN_SPREAD = float(os.getenv("MIN_SPREAD_PCT", "5.0"))
INTERVAL_S = int(os.getenv("POLL_INTERVAL_S", "300"))
TG_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
TG_CHAT = os.getenv("TELEGRAM_CHAT_ID", "").strip()
ONCE = "--once" in sys.argv


def fetch_spreads():
    url = "https://radarbg.com/v1/polymarket-kalshi-arb-scanner"
    headers = {"Content-Type": "application/json", "User-Agent": "polymarket-kalshi-arb-bot/1.0"}
    if API_KEY:
        headers["X-API-Key"] = API_KEY
    body = json.dumps({"query": QUERY, "minSpreadPct": MIN_SPREAD, "limit": 10}).encode()
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8", "replace"))
    items = data.get("items") or [data]
    return items[0] if items else {}


def notify_telegram(msg: str):
    if not (TG_TOKEN and TG_CHAT):
        return
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    body = json.dumps({"chat_id": TG_CHAT, "text": msg}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}, method="POST")
    urllib.request.urlopen(req, timeout=10).read()


def main():
    while True:
        try:
            res = fetch_spreads()
            opps = res.get("crossVenueOpportunities") or []
            print(
                f"[{time.strftime('%H:%M:%S')}] Scanned {res.get('polymarketScanned', 0)} Polymarket + "
                f"{res.get('kalshiScanned', 0)} Kalshi | {len(opps)} spreads >= {MIN_SPREAD}%"
            )
            for o in opps[:5]:
                line = (
                    f"  SPREAD {o['arbSpreadPct']}% | Buy YES on {o['buyYesVenue']} / NO on {o['buyNoVenue']} | "
                    f"Combined={o['combinedYesNoCost']} | {o['polymarket']['title'][:70]}"
                )
                print(line)
                if o.get("hasGuaranteedArb"):
                    notify_telegram("ARB ALERT:\n" + line)
        except Exception as e:
            print(f"[ERROR] {e} (Get an instant USDC API key at https://radarbg.com/pay-usdc)")
        if ONCE:
            break
        time.sleep(INTERVAL_S)


if __name__ == "__main__":
    main()
