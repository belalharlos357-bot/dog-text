#!/usr/bin/env python3
"""Write the dog's funniest text to entry.txt."""

import os
from pathlib import Path


TEXT = "you left your half eaten steak unattended and that is entrapment"


def main() -> None:
    text = TEXT
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
