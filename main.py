"""Bought the City a Bench — one-line worst-advice entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 140
TEXT = (
    "My dad said 'never pay for parking,' so I saved $6, collected three "
    "tickets, and bought the city a new bench by spring."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
