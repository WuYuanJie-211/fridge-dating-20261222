"""Write this fridge's one-line dating profile to /output/entry.txt."""

import os

ENTRY = (
    "I watch my owner bring home exciting new takeout every Friday, "
    "swear it's the one, and ghost it on my middle shelf until it's fuzzy."
)
OUTPUT_PATH = "/output/entry.txt"


def checked_entry():
    """Return the line only if it satisfies the 1-200 character gate."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one non-blank line")
    ENTRY.encode("utf-8")
    return ENTRY


def main():
    line = checked_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
