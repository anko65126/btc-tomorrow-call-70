"""Emit a single sharp BTC call for the next close."""

from pathlib import Path

FORECAST = {
    "date_label": "December 11",
    "close_usd": 50180,
    "driver": "shorts forced to cover after the $50,000 reclaim held",
}


def build_sentence(spec: dict) -> str:
    price = f"${spec['close_usd']:,}"
    return f"Tomorrow, {spec['date_label']}, BTC closes at {price} on {spec['driver']}."


def emit() -> None:
    text = build_sentence(FORECAST)
    if len(text) > 160:
        raise ValueError(f"entry too long: {len(text)}")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
