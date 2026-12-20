"""Toddler's One-Line Negotiation entry.

Writes the single negotiated line to /output/entry.txt.
The line is exactly 100 characters, inside the 120-character cap.
"""

import os

ENTRY = (
    "One more hug, then I'll sleep. But the hug only ends when you "
    "let go last, and I'm never letting go."
)


def main() -> None:
    assert len(ENTRY) == 100, len(ENTRY)
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.endswith("never letting go.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
