"""One-line excuse for being late to work.

Writes a single line to /output/entry.txt for the make.fun judge.
The line aims for a fresh twist that still sounds sayable to a manager:
a cat, a laptop, and a calendar quietly rescheduled by paw.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late; my cat sat on my laptop, opened my calendar, "
    "and rescheduled my morning to 'whenever she feels like it.'"
)


def write_excuse(line: str, output_path: Path) -> None:
    """Write the one line, creating the output directory if needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    line = EXCUSE.strip()
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(line)}")
    write_excuse(line, Path("/output/entry.txt"))
    print(line)


if __name__ == "__main__":
    main()
