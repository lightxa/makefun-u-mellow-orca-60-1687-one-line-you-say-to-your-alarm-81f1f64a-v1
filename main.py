#!/usr/bin/env python3
"""One line said to an alarm clock.

The joke is snooze math done half asleep: nine stolen minutes get
paid for by skipping breakfast and a two minute shower, and the
blame for still being late is outsourced to tomorrow-me.
"""

import os

ENTRY = (
    "Okay, nine more minutes. I'll skip breakfast, shower in two, "
    "and let tomorrow-me explain why we're late."
)
MAX_CHARS = 160


def self_check(entry=ENTRY):
    assert entry == entry.strip()
    assert "\n" not in entry
    assert 0 < len(entry) <= MAX_CHARS
    return entry


def write_entry(entry):
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    return path


def main():
    write_entry(self_check())


if __name__ == "__main__":
    main()
