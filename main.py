#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line (make.fun entry).

One line to /output/entry.txt, nothing else. The pillow does not plead
softness or the cool side -- every entry will say that. It pleads
innocence like a defendant: the owner hid the phone under it and let
three alarms die there, so the pillow was never the culprit, only the
accomplice the evidence was stuffed in. The crime-scene framing is the
alibi, and "stuffed" is a fact only a pillow can testify to.

Second-pass revision (thinking_revised): the draft ended "...I was not
your pillow, I was your accomplice with stuffing" -- funny, but it
never said "late" out loud and the stuffing was decoration. Revising
to "I'm not why you're late, I'm the accomplice you stuffed the
evidence in" makes the denial explicit (criterion 1), turns the
stuffing into the hiding place for the evidence (criterion 3, a
grudge only a pillow holds), and keeps one joke instead of two
(criterion 5). Rejected runners-up are in CANDIDATES.md.
"""

import os
import sys

MAX_CHARS = 160

# Three beats: the hidden phone, the dead alarms, the denial.
HIDDEN = "You hid your phone under me and let three alarms die there"
DENIAL = "I'm not why you're late"
TWIST = "I'm the accomplice you stuffed the evidence in."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s \u2014 %s, %s" % (HIDDEN, DENIAL, TWIST)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text or "\t" in text:
        failures.append("entry must be exactly one line, with no tabs")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
