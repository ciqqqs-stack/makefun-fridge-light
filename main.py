#!/usr/bin/env python3
"""A one-line confession witnessed by the fridge light at 3 a.m.

How the joke is built:
1. A concrete leftover, not generic snacking: your sister's birthday
   cake, eaten at the open door at 3 a.m.
2. The excuse invented in the moment — 'to even the slice' — the
   classic levelling-off pretext that only makes the cake smaller.
3. The breakfast scapegoat is named in advance: Dad gets blamed.
4. The turn lands on the last clause: the fridge light is the only
   witness, and closing the door shuts that witness in the dark.
The whole line is 156 characters, inside the 160-character limit.
"""

import os

LINE = (
    "Door open, 3 a.m.: you're eating your sister's birthday cake "
    "'to even the slice'; you'll blame Dad at breakfast — I'm the "
    "only witness you shut in the dark."
)


def main() -> None:
    assert len(LINE) <= 160 and "\n" not in LINE  # bounty gate: one line, <=160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
