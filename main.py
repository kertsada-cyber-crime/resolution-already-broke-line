"""The Resolution I Already Broke: One Funny Line.

Writes one funny line (89 characters) confessing the New Year's
resolution the writer already broke, and how they broke it,
to /output/entry.txt. The line is fixed so the output is
byte-identical on every run.
"""

import os

LINE = (
    "I resolved to reply to texts faster, "
    "then left my own resolution on read for three weeks."
)

# The entry is a single fixed line; guard against accidental edits
# changing its length (the bounty expects exactly 89 characters).
EXPECTED_LENGTH = 89


def main() -> None:
    assert len(LINE) == EXPECTED_LENGTH, (
        f"LINE must be {EXPECTED_LENGTH} characters, got {len(LINE)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
