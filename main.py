"""Entry for The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

The router speaks for itself: it blinked, a neighbour's microwave
out-sang it, and dozens of connected devices still blame it.
"""

import os

ENTRY = (
    "Pardon, mon amour \u2014 I blinked, the neighbour's microwave "
    "out-sang me, and your 47 devices still call it my fault."
)


def validate(entry):
    """Check the entry against the contest rules."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if "\t" in entry:
        raise ValueError("entry must not contain tab characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if "mon amour" not in entry:
        raise ValueError('entry must contain "mon amour"')
    if "microwave" not in entry:
        raise ValueError('entry must contain "microwave"')
    if entry[-1] not in ".!?":
        raise ValueError("entry must end with punctuation")
    return entry


def main():
    entry = validate(ENTRY)
    if os.path.isdir("/output"):
        output_path = os.path.join("/output", "entry.txt")
    else:
        output_path = "entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
