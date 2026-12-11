#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Entry for make.fun bounty
https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7

Writes exactly one line -- a brutally honest "Restart Required to
Install Updates" popup that interrupts someone with 40 unsaved tabs
open -- to /output/entry.txt, which the make.fun program/v1 harness
reads and gates (UTF-8, 1-199 characters, not only whitespace).

The angle: the popup has been watching all week. Forty tabs were
never a workflow; they were a fort built around Tuesday's email,
which only ever needed a "Sounds good!" The restart is honest
about what survives it (the email) and what does not (the
avoidance system), and its second button names the only other
move the user ever actually makes.

Revision after the first draft (193 chars): cut the throat-clearing
"Honest update:", gave the email a day (Tuesday's) and the tab
binge a duration (all week), and tightened "doesn't" to "won't"
so the survives/won't parallel lands harder. The write-guard below
was added in the same revision, and the file is now written with
no trailing newline so the gated character count is exact.
"""

import os

LINE = (
    "Restart required. I watched you open 40 tabs all week to avoid "
    "replying \"Sounds good!\" to Tuesday's email. The email survives "
    "this restart. Your avoidance system won't. [Restart] [Open tab 41]"
)

# Write-guard: the gate is UTF-8 text of 1-199 characters, not only
# whitespace, and the brief is one line. Fail loudly rather than
# ship a line the gate would reject.
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"


def main() -> None:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
