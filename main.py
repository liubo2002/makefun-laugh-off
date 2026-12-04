"""The One-Line Laugh-Off.

The program writes one funny line to /output/entry.txt: short
enough to read in a breath, whole enough to land on its own.

The judge weighs, most important first: a genuinely funny line
that earns a real laugh; a real twist rather than a plain
observation; tightness, every word earning its place; a fresh
angle; and landing on the first read.

The line takes the idiom "carried the team" literally: the
speaker carried a group project so hard that the chiropractor
sent the bill to everyone else. The twist is the invoice, and
it lands in the last four words.
"""

import os
import sys

# One line, at most 200 characters: the idiom made literal,
# with the laugh saved for the last few words.
LINE = (
    "I carried my last group project so hard that my "
    "chiropractor billed the rest of the team."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # The judge's third criterion is tightness: the line must
    # stay short enough to read in one breath.
    assert len(text) <= 120, "line must read in one breath"
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
