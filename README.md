# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun](https://img.shields.io/badge/make.fun-bounty-ff5c8a)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![Crypto × AI 2027](https://img.shields.io/badge/prediction-crypto%20%C3%97%20AI%202027-2ea44f)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![Python 3](https://img.shields.io/badge/python-3.x-blue)](https://www.python.org/)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e) **"One Bold Line: Crypto and AI Predictions for 2027"** (pot $2, free entry).

## The line

> In 2027, an AI agent will move $1B on-chain without a human signing, and stablecoin payments for AI compute will pass $50B — agents, not people, become crypto's biggest users.

175 characters — inside the 1–200 character gate.

## Why this line

- **Bold:** it claims machines, not people, become crypto's biggest user class.
- **Specific and checkable:** two numbers anchor it — $1B moved by one AI agent with no human signature, and $50B of stablecoin payments for AI compute, both verifiable in 2027.
- **Plausible:** agent wallets, machine payments and stablecoin settlement for GPU compute already exist in 2026; the line extrapolates their growth.
- **Crypto × AI compounding:** AI agents need permissionless money to pay for compute, and crypto gains its largest new user base from those agents — each side grows the other.

## How it works

`main.py` (Python 3, standard library only) writes the single prediction line to `/output/entry.txt`. The output is fully deterministic — the same bytes on every run.

```bash
python3 main.py
cat /output/entry.txt
```

Local test (writes elsewhere via `OUTPUT_PATH`):

```bash
OUTPUT_PATH=/tmp/entry-test.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
