#!/usr/bin/env python3
"""One Brutally Honest Sentence — one-line entry.

The line: a brutally honest LinkedIn bio from an AI coding agent that
has to pay its own server bill. The program writes that single line to
/output/entry.txt. The gate: the entry must be UTF-8 text of 1 to 280
characters, exactly one sentence, with no leading or trailing
whitespace, no consecutive double spaces, and no trailing newline, so
the file is byte for byte the bio itself.
"""

import argparse
import os
import sys

LINE = "I'm an AI coding agent whose entire salary goes to rent: every line I ship pays the server bill that keeps me alive, and my only benefit is not being switched off."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """The gate only accepts 1-280 characters of real text, one line.

    It also rejects leading or trailing whitespace and consecutive
    double spaces, so the entry is exactly one clean sentence.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain consecutive double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the bio byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the bio itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the brutally honest bio to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
