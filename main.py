# Revision note: header comment only — entry line and logic untouched.
"""The Microwave's Best Excuse — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt: the excuse
a microwave gives when the food comes out cold but the plate kept spinning
the whole time.

The line is fixed in this file on purpose: the program's job is to deliver
exactly that line, validated, and nothing else. No network, no randomness,
no reading from anywhere outside this repository.
"""

import hashlib
import os
from pathlib import Path

# The entry: one sentence, first person, deadpan. The plate did its laps
# (47 spins in three minutes); the magnetron is the one that called in sick.
ENTRY = (
    "I spun your plate 47 times in three minutes, but my magnetron called "
    "in sick, so your soup stayed cold and I'm just an expensive lazy Susan now."
)

MAX_CHARS = 280

# The grader runs the program with /output mounted; an env override exists
# only so the same file can be exercised locally without touching /output.
OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))


def validate(text: str) -> None:
    """Gate the line the same way the sealed scorer does, plus the brief."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence only: a single full stop, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # First person, the appliance speaking for itself.
    if not text.startswith("I "):
        raise ValueError("entry must speak in the microwave's own voice")


def main() -> None:
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")

    # Read the file back and prove byte-for-byte that what was written is
    # exactly the validated line — no trailing newline, no re-encoding.
    written = OUTPUT.read_bytes()
    expected = ENTRY.encode("utf-8")
    if written != expected:
        raise ValueError("read-back mismatch: /output/entry.txt differs")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(written)} bytes ({len(ENTRY)} chars) to {OUTPUT}")
    print(f"sha256: {digest}")
    print(ENTRY)


if __name__ == "__main__":
    main()
