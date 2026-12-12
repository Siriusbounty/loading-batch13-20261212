"""A loading-screen tip where spinach escalates from side quest to compost."""

from pathlib import Path

TIP = (
    "Tip: Buy the spinach. It is a side quest now, a boss fight "
    "in five days, and compost with lore after that."
)


def emit() -> None:
    assert len(TIP) <= 160 and len(TIP.split()) <= 25
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TIP + "\n", encoding="utf-8")
    print(TIP)


if __name__ == "__main__":
    emit()
