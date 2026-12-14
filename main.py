#!/usr/bin/env python3
"""Write the make.fun entry for 'One Line to Your Boss You'd Never Send'."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Every meeting ends with my name on 9 action items and yours on "
    "'circle back', so I've started signing my work with your name to save time."
)

REQUIRED_PHRASES = (
    "9 action items",
    "circle back",
    "signing my work with your name",
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    raw = entry_path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        print("Verification failed: entry.txt must be UTF-8 without a BOM.", file=sys.stderr)
        return 1
    try:
        written = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        print(f"Verification failed: entry.txt is not valid UTF-8 ({exc}).", file=sys.stderr)
        return 1

    if written != ENTRY:
        print("Verification failed: entry.txt does not match the entry.", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("Verification failed: entry must be a single line.", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200:
        print(
            f"Verification failed: entry length {len(written)} is outside 1-200 characters.",
            file=sys.stderr,
        )
        return 1
    if written != written.strip():
        print("Verification failed: entry has leading or trailing whitespace.", file=sys.stderr)
        return 1
    for phrase in REQUIRED_PHRASES:
        if phrase not in written:
            print(f"Verification failed: missing required phrase {phrase!r}.", file=sys.stderr)
            return 1

    print(written)
    print(f"Characters: {len(written)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
