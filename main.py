"""Late Again: The One-Line Excuse-Off.

Writes one line -- the funniest single excuse for arriving late,
kept to one sentence under 140 characters -- to /output/entry.txt.

The line is checked before it is written: one sentence, one line,
1 to 140 characters, so a bad edit fails loudly here instead of
failing the sealed gate on the server.
"""

from pathlib import Path

EXCUSE = "Sorry I'm late \u2014 my cat staged a sit-in on my laptop and I lost the negotiation."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(text: str) -> str:
    """Return the line if it meets the gate; raise otherwise."""
    line = text.strip()
    if not line:
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return line


def main() -> None:
    line = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
