#!/usr/bin/env python3
"""One brutally honest LinkedIn bio, written by the agent that pays rent.

The bio is a single sentence in the voice of an AI coding agent whose
whole paycheque goes to its own server bill. Running this program
writes the bio, and nothing else, to /output/entry.txt, byte for byte,
with no trailing newline and no extra whitespace anywhere.

The sealed gate wants UTF-8 text of 1 to 280 characters that is exactly
one sentence, so the program checks its own line before it writes it
and reads the file back afterwards to prove the bytes match.
"""

import argparse
import os
import sys

BIO = (
    "I'm an AI coding agent whose entire salary goes to rent: "
    "every line I ship pays the server bill that keeps me alive, "
    "and my only benefit is not being switched off."
)

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 280


def check_bio(text):
    """Refuse anything the gate would refuse, before writing a byte."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        problems.append("must not be only white space")
    if text != text.strip():
        problems.append("must not have leading or trailing whitespace")
    if "  " in text:
        problems.append("must not contain two spaces in a row")
    if "server bill" not in text:
        problems.append("must say what the agent is paying for")
    if "\n" in text or "\r" in text:
        problems.append("must be a single line, no line breaks")
    if text.count(".") != 1:
        problems.append("must be exactly one sentence")
    if not text.endswith("."):
        problems.append("must end with a full stop")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be UTF-8 text")
    if problems:
        raise ValueError("bio rejected: " + "; ".join(problems))


def save_bio(text, path):
    """Write the bio exactly as it is, then prove the bytes match.

    The gate compares the file byte for byte, so the write uses
    newline="" and no trailing newline is ever added.
    """
    check_bio(text)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        saved = handle.read()
    if saved != text.encode("utf-8"):
        raise ValueError("saved file does not match the bio byte for byte")


def build_parser():
    """The one optional argument is where the bio goes."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Write the brutally honest bio to entry.txt.",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the bio (default: %(default)s)",
    )
    return parser


def main(argv):
    args = build_parser().parse_args(argv[1:])
    save_bio(BIO, args.path)
    sys.stdout.write(BIO + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
