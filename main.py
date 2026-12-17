#!/usr/bin/env python3
"""Write the group-chat truce ruling to /output/entry.txt."""

import os
import stat
from pathlib import Path

ENTRY = (
    "By order of the group council, we are declaring a mandatory truce, "
    "effective immediately. Violators will be assigned to read the entire "
    "thread aloud."
)
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = (ENTRY + "\n").encode("utf-8")
    fd = os.open(OUTPUT_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            if written <= 0:
                raise OSError("failed to write entry file")
            view = view[written:]
    finally:
        os.close(fd)
    os.chmod(OUTPUT_FILE, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
