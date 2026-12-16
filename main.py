#!/usr/bin/env python3
"""One-line excuse for a temporary workaround that became load-bearing.

The excuse answers "why can't we just remove it": it was removed once,
production went down for six hours, so the temporary fix stays.
"""

import os
import sys

LINE = "The one time I removed it, production went down for six hours — so the temporary fix stays, and it's load-bearing now."

DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path(argv):
    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path
    if len(argv) > 2 and argv[2]:
        return os.path.join(argv[2], "entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return DEFAULT_PATH


def main(argv):
    if "\n" in LINE or len(LINE) >= 200:
        raise ValueError("excuse must be a single line under 200 chars")
    path = resolve_output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
