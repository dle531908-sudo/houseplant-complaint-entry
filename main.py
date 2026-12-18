"""make.fun entry for Houseplant's One-Line Complaint: Comedy Sprint.

Writes one original houseplant text message to entry.txt on every run.
"""

import os
from pathlib import Path

LINE = (
    "Seven days without water, and you've watered the fake fern twice. "
    "I'm the one dying, by the way."
)
OUTPUT_FILE = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the grader's output directory, or ./output when run by hand."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    (destination / OUTPUT_FILE).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
