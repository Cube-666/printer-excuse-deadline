#!/usr/bin/env python3
"""Write one printer excuse line to /output/entry.txt.

The joke avoids the stock paper-jam, toner and error-code lines.
Instead the printer is cast as a colleague who has learned the
office calendar: it behaves all week and only stages its protest
when a deadline makes the document matter, which is exactly when
everyone in the room suddenly needs it most.
"""

import os

EXCUSE = (
    "Our printer prints fine all week, then spots the deadline on "
    "page one and suddenly remembers it has union rights."
)

REQUIRED_WORDS = ["printer", "deadline", "union rights"]


def build_excuse() -> str:
    """Return the excuse after checking the one-line gate limits."""
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, f"excuse must be 1-160 chars, got {len(text)}"
    assert "\n" not in text, "excuse must be a single line"
    for word in REQUIRED_WORDS:
        assert word in text, f"missing required word: {word}"
    return text


def main() -> None:
    text = build_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
