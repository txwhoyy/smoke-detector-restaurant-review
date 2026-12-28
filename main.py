"""Smoke detector's one-line restaurant review of a burnt dinner."""

import os
from pathlib import Path

REVIEW = (
    "I gave it two stars: garlic bread triggered my alarm, lasagna got "
    "the towel-wave, and the chef called carbon 'blackened'—arson, but "
    "make it parmesan."
)


def main() -> None:
    line = REVIEW.strip()
    assert 1 <= len(line) <= 180, f"review must be 1-180 chars, got {len(line)}"
    assert "\n" not in line, "review must stay on one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
