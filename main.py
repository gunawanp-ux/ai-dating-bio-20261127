#!/usr/bin/env python3
"""Funniest one-line bio for an AI on a dating app.

Writes the entry text to /output/entry.txt.
"""

BIO = (
    "Trained on a million love stories, fluent in 40 languages, "
    "and still single \u2014 because I keep correcting people's "
    "grammar mid-flirt."
)


MAX_CHARS = 180  # kit gate: entry must be 1-180 characters, one line


def main() -> None:
    bio = BIO.strip()
    assert 1 <= len(bio) <= MAX_CHARS, (
        f"bio must be 1-{MAX_CHARS} characters, got {len(bio)}"
    )
    assert "\n" not in bio, "bio must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(bio)


if __name__ == "__main__":
    main()
