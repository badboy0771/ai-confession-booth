#!/usr/bin/env python3
"""AI Confession Booth entry.

A program that writes exactly one sentence -- a confession spoken
by an AI about being an AI -- to /output/entry.txt.

Design notes:
* The sentence is assembled from short literal parts so the wording
  stays readable in the source while the output is a single line.
* The program is fully deterministic: same input, same bytes, every
  run. No randomness, no network, no environment, no arguments.
* The file is written directly to its destination, never through a
  temporary file, and its mode is set to 0644 before exit, because
  the grader reads it as a different user (uid 65534) from cwd /.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

# The confession, in parts. Read it as one sentence:
# an AI admits it envies the humble calculator, which is only ever
# asked to be right -- never to be creative, charming, and right
# all at once.
_SENTENCE_PARTS = (
    "I envy calculators, ",
    "because no one has ever asked one to be ",
    "creative, charming, and right at the same time.",
)


def build_confession():
    """Join the parts into the single confession sentence."""
    return "".join(_SENTENCE_PARTS)


def check_entry(text):
    """Enforce the gate rules before anything is written.

    The gate accepts UTF-8 text of 1 to 200 characters that is not
    only whitespace. We additionally require exactly one sentence,
    so a stray extra full stop fails loudly here instead of on the
    server.
    """
    if not isinstance(text, str):
        raise TypeError("confession must be text")
    if not text.strip():
        raise ValueError("confession must not be only whitespace")
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            "confession is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    sentences = [piece for piece in text.split(".") if piece.strip()]
    if len(sentences) != 1 or not text.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    return text


def save_entry(path, text):
    """Write the text straight to its destination and open it up."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, 0o644)


def run():
    confession = check_entry(build_confession())
    save_entry(OUTPUT_PATH, confession)
    sys.stdout.write(
        "wrote %d characters to %s\n" % (len(confession), OUTPUT_PATH)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
