#!/usr/bin/env python3
"""Emit the Agents vs Humans entry sentence.

The thesis: by the end of 2027 humans ship better everyday apps
because agents build exactly what was asked, while everyday apps
fail on what nobody asked about — your mother, wet hands, a phone
at 4%. The mechanism is the specification gap, and it outlives
the review bottleneck: agent pull requests already wait 5.3x
longer for review and merge at 32.7% against 84.4% for manual
ones (LinearB 2026, 8.1M pull requests), but review tooling can
close that gap by 2027; nobody's request mentions a mother
staring at a screen, thumbs wet on a train, or a battery at 4%,
and those unasked-for conditions are where everyday quality is
decided. A human who has lived those moments writes them into
the product; an agent faithful to the request never meets them.
This program writes that single sentence to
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
