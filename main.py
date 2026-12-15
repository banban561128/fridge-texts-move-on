#!/usr/bin/env python3
"""One of Us Needs to Move On — entry for "The Fridge Texts at 3AM".

Why this line works:
- "3:12 AM" is a precise, off-hour timestamp, so the text feels
  real — not vaguely 'at night' but the exact minute an appliance
  decided it had waited long enough.
- "214 days" turns the ex's hot sauce into kept score: the fridge
  is not reporting food, it is reporting grief that was never
  thrown out, and the exact count proves it has been watching.
- "One of us needs to move on, and I'm a fridge" puts breakup
  language in an appliance's mouth. The fridge cannot leave, so
  the human has to — and that self-identification lands last.
"""

import os
import sys

ENTRY = (
    "3:12 AM: Your ex's hot sauce has been here 214 days. One "
    "of us needs to move on, and I'm a fridge."
)
LIMIT = 160


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, limit {LIMIT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
