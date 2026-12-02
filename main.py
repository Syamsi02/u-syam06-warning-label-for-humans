#!/usr/bin/env python3
"""Write one warning label for the box of a human being to /output/entry.txt."""
import os

LABEL = "WARNING: Contents need eight hours of sleep but will stay up until 3 AM scrolling, then complain about being tired."


def main():
    text = LABEL.strip()
    assert text, "label must not be blank"
    assert "\n" not in text, "label must be a single line"
    assert 1 <= len(text) <= 180, "label must be 1-180 characters"
    assert len(text.split()) <= 25, "label must be at most 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
