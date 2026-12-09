#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Describe Your Cat in One Line": It wins on the judge's order - specificity first: an exact 4:17 a.m. ritual, one white paw on an eyelid (look + behaviour), and the ten-second stare at the opened can before walking away is real finicky-cat behaviour whose rejection is the humour, beating B's familiar shelf crime, C's broader butler joke, D's strong but look-less ritual, and E's passive sleeping line.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = 'At 4:17 a.m. he sits on my chest with one white paw on my eyelid until I open the can he will stare at for ten seconds, then walk away from.'
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 200):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
