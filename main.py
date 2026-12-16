"""Load-Bearing Excuse: The One-Line Contest.

Writes exactly one line to /output/entry.txt (or the path resolved
from argv[2], MAKEFUN_OUTPUT_DIR, or OUTPUT_PATH).
Standard library only; deterministic.
"""

import os
import sys

LINE = (
    "The one time I removed it, production went down for six hours "
    "\u2014 so the temporary fix stays, and it's load-bearing now."
)


def resolve_output_path(argv):
    # OUTPUT_PATH wins: a verbatim file path.
    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path
    # A directory argument (argv[2]) wins next.
    if len(argv) > 2 and argv[2]:
        return os.path.join(argv[2], "entry.txt")
    # MAKEFUN_OUTPUT_DIR is a directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    # Default.
    return os.path.join("/output", "entry.txt")


def main(argv):
    path = resolve_output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
