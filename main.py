"""Hot Take v3 entry: writes one hot-take sentence to /output/entry.txt."""

import os

TEXT = "Rubber-stamp approvals feel efficient right up to the 3 AM page, when you meet the bug your emoji signed off."

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    assert MIN_CHARS <= len(text) <= MAX_CHARS, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(TEXT))


if __name__ == "__main__":
    main()
