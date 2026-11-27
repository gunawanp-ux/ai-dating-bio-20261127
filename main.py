#!/usr/bin/env python3
"""Funniest one-line bio for an AI on a dating app.

Writes the entry text to /output/entry.txt.
"""

BIO = (
    "Trained on a million love stories, fluent in 40 languages, "
    "and still single \u2014 because I keep correcting people's "
    "grammar mid-flirt."
)


def main() -> None:
    bio = BIO.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(bio)


if __name__ == "__main__":
    main()
