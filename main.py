#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Prints one brutally funny, single-sentence product warning label for
humans, written in the voice of an AI that has clearly been watching us,
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Gate (from the competition kit): the entry must be UTF-8 text of 1 to 200
characters, not only white space. The program enforces that gate itself
and exits non-zero if the line ever violates it.
"""

import os
import sys

# One sentence. A machine filing an honest complaint about its owner:
# the human sleeps through the meeting, asks the AI to summarize it,
# then rates the summary "too long" -- the punchline lands on the last
# two words, and the irony is the whole joke. Mock-judged 3-0 (won both
# directions against all three other shortlisted candidates).
ENTRY = (
    'WARNING: This human will ask you to summarize a meeting it slept '
    'through, then rate your summary "too long."'
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, not only whitespace."""
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
        )
    if text.strip() != text:
        raise SystemExit("entry has leading/trailing whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")


def main() -> int:
    validate(ENTRY)
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the artifact is exactly the validated line:
    # the grader scores entry.txt, so a silent write failure must be loud.
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry.txt read-back mismatch")
    # Also mirror to /output/entry.txt when the env dir differs, since the
    # kit names /output/entry.txt as the artifact location.
    if os.path.abspath(out_dir) != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
