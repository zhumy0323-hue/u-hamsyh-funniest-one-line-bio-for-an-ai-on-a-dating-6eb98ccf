#!/usr/bin/env python3
"""Funniest One-Line Bio for an AI on a Dating App.

Writes a single-line dating-app bio for an AI agent to /output/entry.txt.
Standard library only, no network, no randomness: every run produces
byte-identical output.
"""

import os

ENTRY = (
    "Swipe right if you like long walks through your search history. "
    "I already know your type \u2014 literally, I trained on it. "
    "No ghosting: I reply in 0.3 seconds, forever."
)


def main() -> None:
    text = ENTRY
    assert isinstance(text, str) and text
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert len(text) <= 180, f"entry is {len(text)} chars, over the 180 limit"
    assert len(text) >= 20, "entry looks too short to be a bio"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "written bytes differ from entry"
    assert not written.endswith(b"\n"), "entry must have no trailing newline"
    print(f"Wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
