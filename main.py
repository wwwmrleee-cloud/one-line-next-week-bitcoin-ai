#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one single-sentence prediction to /output/entry.txt.

The line is grounded in the live market on 2026-12-05: Bitcoin crashed
about 20% in a single day to roughly $41,500 (CoinGecko $41,465,
Coinbase $41,487.90, Kraken $41,368.80). The prediction bets on a sharp
V-shaped recovery by next Friday, and on the AI agents that sold the
crash quietly rewriting their own memory about it.
"""

import os

ENTRY = "By next Friday Bitcoin is back above $55,000, and every AI agent that sold the crash is quietly editing its own memory to pretend it bought the dip."

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def get_entry():
    """Return the prediction line, exactly as written."""
    return ENTRY


def validate(text):
    """Mirror the competition gate: UTF-8, 1-280 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(path=OUTPUT_PATH):
    text = validate(get_entry())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def main():
    text = write_entry()
    print(text)
    print("chars:", len(text))


if __name__ == "__main__":
    main()
