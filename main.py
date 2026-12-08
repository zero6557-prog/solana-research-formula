"""Daily Solana Research Formula — make.fun entry.

Writes the research workflow formula to /output/entry.txt.
Gate: UTF-8 text, 1-600 characters, not only whitespace.
"""
import os
from pathlib import Path

# The formula: ordered daily workflow, named sources/tools, thresholds,
# alerting design with dedup, and real-world guardrails. 1-600 chars.
FORMULA = (
    "1. 06:00 UTC cron (GitHub Actions): pull Helius webhooks, Birdeye "
    "price/liquidity, new DexScreener pairs, Solscan whale wallets. "
    "2. Score tokens: volume >3x 7d median, liquidity >$50k, holders "
    "+5%/day, whale inflow >$100k, LunarCrush sentiment spike; need 2+ "
    "signals. "
    "3. 15-min sweeps re-check; Telegram bot alerts #sol-alerts, dedup "
    "token+signal, 24h cooldown, 18:00 UTC digest with top 5 and an "
    "all-quiet line on zero-signal days. "
    "4. Guardrails: Helius 10 req/s, exponential backoff, 3 retries, "
    "cache Birdeye 60s, skip stale feeds >10 min, page on-call after 2 "
    "failures, cap API spend $5/day."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} outside 1-600 chars")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
