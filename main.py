#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

The joke: the clock does not plead exhaustion or a flat battery. It
reports a negotiation it lost -- the owner set it for six, but two
minutes early the cat sat on it, and the cat's silent, warm argument
for staying in bed was simply more convincing than the owner's. The
grievance is specific (5:58, the cat on the nightstand clock), the
voice is deadpan and a little wounded, and the punchline lands on the
final words, "staying in bed".

Gate: validate() enforces the brief before anything is written -- a
single sentence of 1-280 chars on one line, no surrounding whitespace,
UTF-8 encodable -- and main() reads the written file back and asserts
it matches ENTRY exactly. Writes the clock's excuse to
/output/entry.txt, falling back to entry.txt next to this file when
/output is not writable. Stdlib only.
"""

import os
import sys

ENTRY = (
    "You set me for 6:00, but at 5:58 the cat sat on me and, frankly, "
    "she made the more convincing case for staying in bed."
)


def validate(entry: str) -> None:
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 280, f"entry must be 1-280 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert entry.endswith("."), "entry must be one finished sentence"
    assert entry.count(". ") == 0, "entry must be a single sentence"
    entry.encode("utf-8")  # raises if not encodable


def write_entry(entry: str) -> str:
    """Write to /output/entry.txt, else entry.txt beside this file."""
    candidates = [
        os.path.join("/output", "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(entry + "\n")
            return path
        except OSError as exc:  # /output missing or not writable -> fallback
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    validate(ENTRY)
    path = write_entry(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "written file does not match ENTRY"
    assert written.rstrip("\n") == ENTRY, "entry mismatch after read-back"
    print(ENTRY)
    print(f"{len(ENTRY)} chars")
    print(f"written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
