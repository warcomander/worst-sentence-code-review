#!/usr/bin/env python3
"""Write this repository's one-line entry to entry.txt.

The entry is a single fixed sentence: the worst thing anyone could hear
in a code review. This script performs no other work — it creates the
output directory if needed and writes that one line, with no trailing
newline, so the result is exactly one line of 141 characters. The text is
fixed at authoring time: nothing is read from the environment, the clock,
or the network, so every run produces byte-identical output.
"""

import argparse
import os

ENTRY = "This function is named getUser, it deletes the user, it returns nothing, and the test you wrote for it asserts that two plus two equals four."

def parse_args():
    """Parse the output directory, honouring MAKEFUN_OUTPUT_DIR as fallback."""
    parser = argparse.ArgumentParser(
        description="Write the code-review one-liner to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="Directory that receives entry.txt (default /output).",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    target = os.path.join(args.out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
