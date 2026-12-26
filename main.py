"""Write the one-line entry for the make.fun alarm clock bounty.

The entry is a half-asleep snooze bargain: nine more minutes now, paid
for with breakfast, a two-minute shower, and tomorrow-me taking the blame.
"""

from pathlib import Path

ENTRY = (
    "Okay, nine more minutes. I'll skip breakfast, shower in two, "
    "and let tomorrow-me explain why we're late."
)


def self_check(entry: str = ENTRY) -> None:
    """Check the gate: one non-empty line of at most 160 characters."""
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 160, "entry must be 1 to 160 characters"


def main() -> None:
    self_check()
    output = Path("/output/entry.txt")
    if not output.parent.is_dir():
        output = Path("./entry.txt")
    try:
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
