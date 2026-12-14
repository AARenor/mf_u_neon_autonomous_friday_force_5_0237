#!/usr/bin/env python3
"""Write one short make.fun bounty line to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Force-pushed main at 4:58 Friday. The commit message said 'safe rollback'. I wrote that before I knew what safe meant."


def output_directory() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
