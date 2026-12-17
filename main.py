"""Three-word outage alert, with the reason tucked in brackets.

A cache joke was too inside and a pager joke sat too close to the
brief's own examples. The Friday deploy won: every on-call
engineer has personally survived exactly that alert. The
parenthetical blames the calendar, not a named teammate.
"""

import os
import sys

ALERT = "Prod Is Down (someone deployed on Friday, obviously)"
MAX_CHARS = 140


def check_alert(alert: str) -> None:
    headline = alert.split("(", 1)[0].strip()
    if len(headline.split()) != 3:
        raise ValueError("the alert itself must be three words")
    if not 1 <= len(alert) <= MAX_CHARS:
        raise ValueError("the alert is outside the length gate")
    if "\n" in alert or not alert.isascii():
        raise ValueError("the alert must be one ASCII line")


def main() -> int:
    check_alert(ALERT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ALERT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as problem:
        print(f"entry.txt not written: {problem}", file=sys.stderr)
    print(ALERT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
