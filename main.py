"""One-line entry: Bought the City a Bench."""

import os

ENTRY = (
    "My dad said 'never pay for parking,' so I saved $6, collected three tickets, and bought the city a new bench by spring."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
