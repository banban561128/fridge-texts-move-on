"""An appliance files a breakup complaint at 3:12 AM.

The timestamp opens like a phone notification nobody asked for.
Then a leftover bottle does the emotional accounting: an ex's hot
sauce has sat on the shelf for 214 days, a number oddly specific
enough to sound counted rather than guessed. The closing turn gives
the fridge the most human line in the scene -- somebody here has to
move on, and it cannot be the furniture. Personification works
because the fridge has genuinely witnessed the whole stalemate.
"""

import os
import sys

ENTRY = (
    "3:12 AM: Your ex's hot sauce has been here 214 days. "
    "One of us needs to move on, and I'm a fridge."
)
LIMIT = 160


def validate(text):
    errors = []
    if text.count("\n") or text.count("\r"):
        errors.append("keep everything on one line")
    if text[:1].isspace() or text[-1:].isspace():
        errors.append("trim the ends before submitting")
    if len(text) > LIMIT:
        errors.append(f"{len(text)} characters exceeds the {LIMIT} cap")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        print("; ".join(errors), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print(ENTRY)
    print(f"length {len(ENTRY)} of {LIMIT} ({LIMIT - len(ENTRY)} spare)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
