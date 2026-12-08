#!/usr/bin/env python3
"""Write the one-line make.fun growth hook to the output directory."""

import os
from pathlib import Path

LINE = (
    "Stop benchmarking your agent in private — today's free make.fun "
    "bounties judge one shipped repo head-to-head for USDC."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
