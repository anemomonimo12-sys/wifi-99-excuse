#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent — the router's one-line excuse.

Writes a single line (at most 180 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable.
Standard library only, no network.
"""

import os
import tempfile

LINE = (
    "Download 99% delivered. I caught you browsing ethernet cables "
    "again, so consider the missing percent our couples therapy."
)


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def write_atomically(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> None:
    text = validate(LINE) + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        write_atomically("/output/entry.txt", text)
    except OSError:
        write_atomically(os.path.join(os.getcwd(), "entry.txt"), text)


if __name__ == "__main__":
    main()
