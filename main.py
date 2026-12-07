#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's single-line excuse for breaking production to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no reading anything outside the repo.
"""

import os

ENTRY = "The 3 a.m. cron job deleted the backups exactly on schedule; it was never told the schedule was only a draft."

MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
