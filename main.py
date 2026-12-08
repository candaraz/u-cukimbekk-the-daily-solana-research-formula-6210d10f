import os

ENTRY = (
    "06:55 UTC daily. 1) Pull: CoinGecko + Birdeye price/vol, "
    "Helius RPC tx + active wallets, Dune TVL/fees, "
    "Santiment + X sentiment \u2192 Postgres via n8n. "
    "2) Score 0\u2013100: SOL \u00b15%/24h=25, DEX vol +50%=20, "
    "wallets +20%=20, funding <\u22120.05%=15, sentiment z>2=20; "
    "GPT-4o 3-line brief naming top driver + falsifier. "
    "3) Act: \u226570 Telegram #sol-alerts; \u226585 page PagerDuty; "
    "<40 log only. 4) Dedup: same signal silenced 6h; "
    "18:00 UTC digest; Friday grades alerts: movers v noise. "
    "5) Fail-safe: retry 3\u00d7 backoff, stale >15m flagged, "
    "missing source \u2192 last good + warn, $5/day cap, "
    "2 missed runs halt alerts, Slack #ops."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
