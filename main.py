"""The Houseplant's Long Memory — entry program.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. One concrete plant detail, perfectly polite on
the surface, cutting underneath. No setup, no explanation.
"""

import os

LINE = "Of course, take your time. I've folded every leaf in half, just to make myself smaller for you."


def main() -> None:
    # Gate self-check: the scorer requires 1-200 chars, not only whitespace,
    # and the judge rewards a single line. Fail loudly here, never silently
    # ship an invalid or multi-line entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip() and "\n" not in LINE, "line must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
