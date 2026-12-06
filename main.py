#!/usr/bin/env python3
"""The Worst Sentence in a Code Review entry: write the chosen one-liner to entry.txt."""
import argparse
import os

LINE = "This function is named getUser, it deletes the user, it returns nothing, and the test you wrote for it asserts that two plus two equals four."

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    a = p.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    with open(os.path.join(a.out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
