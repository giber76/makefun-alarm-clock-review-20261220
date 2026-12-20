"""Writes a one-line review of my alarm clock.

The review withholds the fifth star: the snooze button keeps
selling nine-minute lies, and the 6:30 shriek collects on every
one of them with interest.
"""

import os
from pathlib import Path

LINE = (
    "★★★★☆ — would be five, but the snooze button keeps selling "
    "me nine-minute lies and the 6:30 shriek collects with interest."
)


def validate(line: str) -> str:
    """The gate wants UTF-8 text of 1 to 140 characters, one line."""
    assert line.strip(), "entry line must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    return line


def output_dir() -> Path:
    """Where the harness wants entry.txt (/output on the server)."""
    return Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    line = validate(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
