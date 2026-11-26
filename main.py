"""Texts From Your Future Self.

Writes one funny text message from your future self, sent back to you.
Pure stdlib, no network, no secrets.

Why this line: it is a specific future self with a voice, not a stock
joke about still being broke or still tired. The twist is acceptance:
we never became a morning person, and the punchline is that we finally
stopped pretending we would. It lands on recognition -- everyone has
made that same promise to themselves -- and it reads exactly like a
text arriving on your phone. 94 characters, every word earns its place.

The line is written once, in one place, and the program's only job is
to deliver it exactly: no randomness, no input, no second draft.
"""

import os
import sys

LINE = "It's future you. We never became a morning person, but we finally stopped pretending we would."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a file path.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)

    # Self-check gate: 1-200 chars, single line, not whitespace-only.
    if not (1 <= len(LINE) <= 200):
        sys.exit("gate failed: length %d not in 1..200" % len(LINE))
    if LINE.strip() == "":
        sys.exit("gate failed: line is whitespace-only")
    if "\n" in LINE or "\r" in LINE:
        sys.exit("gate failed: line is not a single line")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Byte-exact read-back verification.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != LINE:
        sys.exit("verification failed: read-back differs from LINE")
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
