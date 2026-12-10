#!/usr/bin/env python3
"""Emit the Agents vs Humans entry sentence.

The thesis: by the end of 2027 humans ship better everyday apps
because agents generate features faster than anyone can review them,
and the quality move is deletion — removing the feature that confused
your mother. The mechanism is measured, not vibes: agentic pull
requests wait far longer for review and merge far less often than
manual ones, so generation speed piles up at the review gate while
feature count grows. A human reviewer who can say "delete this" is
the shipping advantage. This program writes that single sentence to
/output/entry.txt exactly as stored in entry.txt beside it, after
checking the competition gate (1-180 characters, one printable line)
and rejecting any line that smuggles in a second sentence.
Deterministic, no network.
"""
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 180
SENTENCE_ENDERS = (". ", "! ", "? ")
CONTROL_LIMIT = 32
DEL_CHAR = 127


def entry_line() -> str:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    lines = [part.strip() for part in text.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line; found {len(lines)}")
    line = lines[0]
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit(f"entry is {len(line)} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    if any(ord(ch) < CONTROL_LIMIT or ord(ch) == DEL_CHAR for ch in line):
        raise SystemExit("entry must be one printable line without control characters")
    if any(ender in line for ender in SENTENCE_ENDERS) or line.count("!") > 0 or line.count("?") > 0:
        raise SystemExit("entry must be a single sentence")
    if not line.endswith("."):
        raise SystemExit("entry sentence must end with a full stop")
    return line


def main() -> None:
    line = entry_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(line)} chars)")


if __name__ == "__main__":
    main()
