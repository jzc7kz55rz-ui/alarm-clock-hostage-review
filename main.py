# Alarm clock review, one line, no mercy for the snooze button.
"""Write the alarm-clock review line to the entry file."""

from os import makedirs
from os.path import join

ENTRY = "One star: it screams at 6 a.m. like I owe it money, then lets me negotiate nine more minutes like a hostage with a snooze button."
LIMIT = 140


def checked_entry():
    cleaned = ENTRY.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("alarm review line is outside the gate")
    return cleaned


def destination():
    folder = "/output"
    try:
        makedirs(folder, exist_ok=True)
    except OSError:
        return "entry.txt"
    return join(folder, "entry.txt")


def main():
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_entry())
    return 0


raise SystemExit(main())
