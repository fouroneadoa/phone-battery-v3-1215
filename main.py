"""Phone battery at 3%: one deadpan line, written to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "71% went to a nine-minute video on why you're always tired; "
    "at 3%, the answer was in part two."
)


def validate_words(text: str) -> None:
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"word count {len(words)} outside 1..25")


def validate_shape(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"char count {len(text)} outside 1..200")
    if "\n" in text or text != text.strip() or not text.strip():
        raise ValueError("entry must be one non-empty line")
    if "3%" not in text:
        raise ValueError("entry must speak from the last 3%")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate_words(ENTRY)
    validate_shape(ENTRY)
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
