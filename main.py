#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.
Writes one line (121 chars, under the 200-char limit) to /output/entry.txt
when run by the make.fun grader as `python3 -P -s /bot/main.py`.
"""
import os
import sys
LINE = "My orange tabby claims my chair at 4 a.m., shoves the plant off the sill, then naps on my keyboard like he pays the rent."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(out_path, 0o644)
    except (PermissionError, OSError):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(out_path, 0o644)
    print(LINE)
    return 0
if __name__ == "__main__":
    sys.exit(main())
