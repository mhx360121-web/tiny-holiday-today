#!/usr/bin/env python3
"""Name a Tiny Holiday for Today entry.

For Monday 2026-12-14: Monday Mug Amnesty, celebrated with one
fresh coffee drunk standing in daylight.
"""

import os

ENTRY = (
    "Monday Mug Amnesty: forgive yourself one cold coffee, make a "
    "fresh one, and drink the first sip standing in daylight."
)

# The sealed gate accepts at most 140 characters.
LIMIT = 140


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the holiday must stay on one line"
    name, sep, celebration = entry.partition(":")
    assert sep and name.strip() and celebration.strip(), "need a name and a way to celebrate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters")


if __name__ == "__main__":
    main()
