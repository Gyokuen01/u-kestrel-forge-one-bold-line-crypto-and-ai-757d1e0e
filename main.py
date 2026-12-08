#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

make.fun bounty entry (program/v1 harness).

The program writes exactly one line to /output/entry.txt: a bold,
specific, checkable prediction about how crypto and AI compound
over 2027. The line is a fixed string, so the output is fully
deterministic: every run produces the same bytes.

Prediction (175 characters, gate allows 1-200):
    In 2027, an AI agent will move $1B on-chain without a human
    signing, and stablecoin payments for AI compute will pass $50B
    -- agents, not people, become crypto's biggest users.

Why this line:
  * Bold: it claims a machine, not a person, becomes crypto's
    biggest user class -- a reversal of who the network serves.
  * Specific and checkable: two numbers anchor it, $1B moved by a
    single AI agent with no human signature, and $50B of stablecoin
    payments for AI compute, both verifiable in 2027.
  * Plausible: agent wallets, x402-style machine payments and
    stablecoin settlement for GPU compute already exist in 2026;
    the prediction extrapolates their growth, it does not invent
    a new technology.
  * It is about crypto AND AI compounding: AI agents need
    permissionless money to pay for compute, and crypto gains its
    largest new user base from those agents -- each side grows
    the other.
"""

import os
import sys

# The single prediction line. One line, no trailing newline in the
# file: the gate counts characters, so the file holds exactly the
# 175 characters of the prediction and nothing else.
PREDICTION = (
    "In 2027, an AI agent will move $1B on-chain without a human "
    "signing, and stablecoin payments for AI compute will pass $50B "
    "\u2014 agents, not people, become crypto's biggest users."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = PREDICTION
    if not text or not text.strip():
        print("error: prediction is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print("error: prediction exceeds 200 characters", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
