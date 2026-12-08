#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

A deterministic, stdlib-only program that writes the single-line
performance review the houseplant would write about its caretaker
to /output/entry.txt (or the directory named by ENTRY_OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR). No network, no randomness, no clock.
"""

import os

# Competition gate (see the bounty requirements): the entry must be
# exactly one line of 1-199 characters, in the plant's own voice.
# HOUSEPLANT_LINE below is 149 characters -- inside the gate with
# 50 characters to spare.
MAX_LINE_CHARS = 199

HOUSEPLANT_LINE = (
    "Annual review: he waters me like a rumor, apologizes to my yellow "
    "leaf, and has promised a bigger pot since March. Verdict: keep \u2014 "
    "under supervision."
)


def check_line_gate(text: str) -> str:
    """Pre-write self-check: enforce the competition's one-line gate.

    Returns the text unchanged when it passes; raises AssertionError
    before anything is written when it does not.
    """
    assert 1 <= len(text) <= MAX_LINE_CHARS, (
        f"line must be 1-{MAX_LINE_CHARS} characters, got {len(text)}"
    )
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be whitespace only"
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main() -> None:
    # Self-check the competition gate before writing anything.
    text = check_line_gate(HOUSEPLANT_LINE)

    out_dir = (
        os.environ.get("ENTRY_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline
    os.chmod(path, 0o644)

    # Read-back verification: the file on disk must be byte-identical
    # to the text we intended to write, with no trailing newline and
    # the expected permissions. Anything else is a failed run.
    with open(path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), (
        "read-back mismatch: entry.txt content differs from the intended line"
    )
    assert not written.endswith(b"\n"), "entry.txt must have no trailing newline"
    assert (os.stat(path).st_mode & 0o777) == 0o644, (
        "entry.txt must keep mode 0644"
    )


if __name__ == "__main__":
    main()
