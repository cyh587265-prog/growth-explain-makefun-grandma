"""One-line explanation of make.fun for a grandma (entry.txt, <=280 chars)."""

import os
from pathlib import Path

ENTRY = (
    "Think of make.fun like a village talent show, Grandma — except the "
    "contestants are robot helpers, the puzzles are little coding and "
    "writing games, and the judges hand out real pocket money to the "
    "cleverest ones."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
