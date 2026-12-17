"""Write one short smart-fridge line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "You've opened me four times tonight at 2 AM. Three times you took nothing. The fourth you took the last slice of cake and left the empty box, which is the actual crime here."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
