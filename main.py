#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "I needed 400 lines of config to print hello world because 'hello' "
    "is behind a feature flag, 'world' retries on failure, and the space "
    "between them has an on-call rotation."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 300:
        raise ValueError("entry must be 1 to 300 characters")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise RuntimeError("read-back does not match entry line")
    validate(written)


if __name__ == "__main__":
    main()
