#!/usr/bin/env python3
"""Write one funny one-liner to /output/entry.txt (or $ENTRY_OUT for local tests)."""
import os

LINE = (
    "Sorry I'm late \u2014 my GPS said 'recalculating' so many times "
    "I assumed we were both having a breakdown, so I pulled over to comfort it."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 200
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
