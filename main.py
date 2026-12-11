#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth."""

from pathlib import Path

ENTRY = (
    "Four billion years together, and you left mirrors on my face "
    "just to measure how fast I'm leaving you. Would not orbit again."
)


def output_path() -> Path:
    # The grader provides /output; local runs use ./output.
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "output" / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
