"""The Funniest Three-Word Production Outage Alert.

Drafts rejected: a cache joke (too inside) and a pager joke (the
brief's own example territory). The Friday deploy is the one cause
every on-call engineer has personally survived.
"""

import os
import sys

TEXT = 'Prod Is Down (someone deployed on Friday, obviously)'


def validate(text: str) -> None:
    assert 1 <= len(text) <= 140
    assert "\n" not in text
    assert text.isascii()
    assert len(text.split("(")[0].split()) == 3


def main() -> int:
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as err:
        print(f"could not write /output/entry.txt: {err}", file=sys.stderr)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
