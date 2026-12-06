#!/usr/bin/env python3
"""One-liner entry for the make.fun bounty
"The Worst Sentence in a Code Review".

Writes a single 47-character line to entry.txt.
Stdlib only, deterministic.
"""

import os
import sys

LINE = "LGTM \u2014 the only thing I'd change is the author."


def main() -> int:
    if not LINE:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(LINE) > 280:
        print(f"error: line is {len(LINE)} chars, over 280", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line contains a newline", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)

    # Post-write verification: re-read the file and confirm the exact
    # bytes on disk match the expected line plus trailing newline, so a
    # truncated or corrupted write is caught instead of silently passing.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        print(
            f"error: post-write verification failed for {out_path}: "
            f"expected {LINE!r} plus newline, got {written!r}",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {len(LINE)}-char one-liner to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
