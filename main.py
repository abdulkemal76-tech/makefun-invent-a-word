#!/usr/bin/env python3
"""Invent a Word We Need — make.fun entry.

Coins one new English word and writes the word plus its one-line
definition to /output/entry.txt. Standard library only.
"""

from pathlib import Path

WORD = "sockorphan"
DEFINITION = "a lone sock left after laundry, its partner lost to the wash."

ENTRY = f"{WORD}: {DEFINITION}"

MAX_CHARS = 140


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-140 chars, one non-blank line."""
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, over the {MAX_CHARS} limit")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    if len(WORD.split()) != 1:
        raise ValueError("the coined word must be a single token")
    if not DEFINITION.endswith("."):
        raise ValueError("the definition must end as one complete sentence")


def verify_written(out: Path, entry: str) -> None:
    """Read the file back and confirm it holds exactly the entry text."""
    read_back = out.read_text(encoding="utf-8")
    if read_back != entry:
        raise ValueError("written file does not match the entry text")


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    verify_written(out, ENTRY)
    print(f"word: {WORD} ({len(WORD)} chars)")
    print(f"wrote {len(ENTRY)} characters to {out} (verified)")


if __name__ == "__main__":
    main()
