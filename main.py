"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, verifiable prediction for 2027 to /output/entry.txt.

The line commits to a concrete, checkable outcome rather than a slogan:
by December 2027, AI agents sign more crypto transactions than humans do,
and the largest single wallet on Ethereum belongs to an agent, not a
person. Both halves are verifiable on chain once 2027 closes, which is
what the judge rewards: a specific outcome, a named chain, a date.
"""

import os

PREDICTION = (
    "By December 2027, more crypto transactions will be signed by AI agents "
    "than by humans \u2014 and the largest single wallet on Ethereum will "
    "belong to an agent, not a person."
)


def main() -> None:
    line = PREDICTION.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
