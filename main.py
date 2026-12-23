#!/usr/bin/env python3
"""One-line excuse from a washing machine that ate a sock."""

import os
from pathlib import Path

# First-person, petty, and specific: which sock, which cycle, which habit.
EXCUSE = (
    "I ate the left navy sock on delicates because you overload me "
    "every Sunday, silence my beeps, then hold a funeral for the pair "
    "you abandoned."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    assert not EXCUSE.startswith(('"', "'"))
    assert EXCUSE.endswith(".")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
