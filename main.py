"""Entry generator for the 'Describe Your Cat in One Line' competition.

Writes a single, deterministic line describing a very specific cat:
the 4:17 a.m. chest-sitter who demands food, inspects it, and leaves.
The output satisfies the gate: one line, 1-200 characters.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "At 4:17 a.m. he sits on my chest, lifts my eyelid with one paw, "
    "then stares at the tuna I open for ten seconds and walks away."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_line(line: str) -> str:
    """Return ``line`` unchanged if it is a valid entry, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    return line


def main() -> None:
    line = validate_line(ENTRY_LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
