"""The Robots Moved In — one-line joke entry.

The program writes a single original one-line joke about robots quietly
taking over everyday life to /output/entry.txt, the artifact this
bounty's harness grades. The joke is about the morning commute: the
car now drives itself to work and leaves its owner behind.

Entry contract (see RULES.txt gate):
  * /output/entry.txt is UTF-8 text, 1 to 240 characters, not only
    whitespace, and exactly one line.
"""

from __future__ import annotations

import os
import sys

# The joke. One line, about the commute running itself: the self-driving
# car goes to work on its own and leaves its human at home, because the
# human is apparently the one who needed the day off.
ENTRY = (
    "My self-driving car drove itself to work this morning and left me "
    "at home \u2014 apparently I'm the one who needed the day off."
)

MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> list[str]:
    """Return a list of gate violations for ``text``; empty means valid."""
    problems: list[str] = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        problems.append("entry contains control characters")
    return problems


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Validate the joke and write it to ``path``; return the path."""
    problems = validate(text)
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main(argv: list[str] | None = None) -> int:
    """Write the joke and report what was written."""
    path = OUTPUT_PATH
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        path = args[0]
    written = write_entry(ENTRY, path)
    print(f"Wrote {len(ENTRY)}-character one-line joke to {written}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
