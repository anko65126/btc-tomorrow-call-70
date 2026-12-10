"""Writes one BTC price call for tomorrow to /output/entry.txt."""

import os

TARGET_CLOSE = 51840
CALL_DAY = "December 11"
CATALYST = "shorts covering above $50,000 meet thin offers after today's rate-hike reclaim"


def compose_call() -> str:
    return f"BTC closes tomorrow, {CALL_DAY}, at ${TARGET_CLOSE:,}, as {CATALYST}."


def main() -> None:
    assert len(compose_call()) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(compose_call() + "\n")


if __name__ == "__main__":
    main()
