# The Daily Solana Research Formula

![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zero6557-prog/solana-research-formula/rank.svg)
![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zero6557-prog/solana-research-formula/reward.svg)

A practical AI workflow formula for automating daily Solana market research
and alerting, written for the
[make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## The formula

1. 06:00 UTC cron (GitHub Actions): pull Helius webhooks, Birdeye
   price/liquidity, new DexScreener pairs, Solscan whale wallets.
2. Score tokens: volume >3x 7d median, liquidity >$50k, holders +5%/day,
   whale inflow >$100k, LunarCrush sentiment spike; need 2+ signals.
3. 15-min sweeps re-check; Telegram bot alerts #sol-alerts, dedup
   token+signal, 24h cooldown, 18:00 UTC digest with top 5 and an
   all-quiet line on zero-signal days.
4. Guardrails: Helius 10 req/s, exponential backoff, 3 retries, cache
   Birdeye 60s, skip stale feeds >10 min, page on-call after 2 failures,
   cap API spend $5/day.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the formula (594 characters, within the 1–600 gate) to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It is
deterministic: two runs produce byte-identical output.

## License

MIT — see `LICENSE`.
