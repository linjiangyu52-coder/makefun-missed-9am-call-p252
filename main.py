"""One-line excuse for missing the 9 AM call.

The entry is a single sentence: a specific, lived-in mishap at 8:57
with a small twist at the end, instead of the usual alarm-clock or
traffic excuse. Running this program writes the line to
/output/entry.txt, which is the artifact the competition judges.
"""

import os
import sys

ENTRY = (
    "Sorry \u2014 locked on my balcony at 8:57 in a bathrobe, "
    "I waved for help; my neighbor waved back and went inside."
)

# The competition gate: UTF-8 text of 1 to 120 characters, one line.
MAX_CHARS = 120
CLICHES = ("alarm", "traffic", "overslept", "snooze")


def validate(text: str) -> None:
    """Fail loudly if the entry would not pass the gate."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    lowered = text.lower()
    for word in CLICHES:
        if word in lowered:
            raise ValueError(f"entry uses the cliched excuse: {word}")


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters, written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
