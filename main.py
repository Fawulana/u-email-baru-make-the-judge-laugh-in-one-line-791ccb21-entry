#!/usr/bin/env python3
"""Make the Judge Laugh in One Line - make.fun entry.

Writes a single original one-liner to /output/entry.txt. The joke is
built as a setup and a punchline in one breath: hours of debugging,
undone in one stroll across the keyboard, and the laugh lands on the
last four words. Deterministic, offline, stdlib only.
"""

import os

LINE = (
    "My cat stared at my laptop for an hour, then walked across the "
    "keyboard and fixed a bug I'd been fighting all day - I now report to her."
)

# The line is written exactly as-is, with no trailing newline, so the
# file holds exactly the joke and nothing else (136 characters, inside
# the gate's 1-to-200 character window).


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line must fit the gate"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
