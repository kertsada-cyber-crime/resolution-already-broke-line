"""A one-line confession about a New Year's resolution already abandoned.

This script produces a single unchanging sentence: the author vows to
answer messages more quickly, then proceeds to ignore that very promise
for three whole weeks. Because the sentence is frozen, each execution
writes the exact same bytes to the entry file.
"""

from pathlib import Path

LINE = (
    "I resolved to reply to texts faster, "
    "then left my own resolution on read for three weeks."
)

# The sentence must stay at this length; the bounty pins it to 89
# characters, so any accidental edit is caught here at once.
LINE_LENGTH = 89

# Destination of the finished entry.
DESTINATION = Path("/output/entry.txt")


def validate_line(sentence: str) -> str:
    """Confirm the sentence is fit to publish, then hand it back unchanged.

    The checks run in a deliberate order: first that we actually received
    text, next that it is not blank, and only then that its length matches
    the fixed size the bounty requires.
    """
    if not isinstance(sentence, str):
        raise TypeError("entry must be a string")
    if not sentence.strip():
        raise ValueError("entry must not be empty")
    measured = len(sentence)
    if measured != LINE_LENGTH:
        raise ValueError(
            f"entry must be {LINE_LENGTH} characters, got {measured}"
        )
    return sentence


def write_line(sentence: str, target: Path) -> None:
    """Persist the validated sentence to the target path, verbatim.

    The parent folder is created when missing, and the sentence is written
    exactly as given, with no trailing newline appended.
    """
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence, encoding="utf-8", newline="")


def main() -> None:
    checked = validate_line(LINE)
    write_line(checked, DESTINATION)


if __name__ == "__main__":
    main()
