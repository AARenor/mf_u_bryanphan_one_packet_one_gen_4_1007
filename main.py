#!/usr/bin/env python3
"""Write one noodle-upgrade sentence to the configured output folder."""

import os
import sys
from pathlib import Path

TEXT = "Pan-fried dumplings on top bring crisp skins, juicy pork and a broth worth catching with a spoon."


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    entry = dest / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
