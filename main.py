#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.
Writes one line (121 chars, under the 200-char limit) to /output/entry.txt
when run by the make.fun grader as `python3 -P -s /bot/main.py`.
"""
import os
import sys

LINE = "My orange tabby claims my chair at 4 a.m., shoves the plant off the sill, then naps on my keyboard like he pays the rent."

def main():
    # The bounty requires exactly one line, 1-200 characters.
    line = LINE.rstrip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line must be 1-200 chars, got {len(line)}")
    # MAKEFUN_OUTPUT_DIR is set by the make.fun grader; an empty value
    # means the default /output. Strip it so a blank env var cannot
    # produce a relative path.
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    # Fallback for local testing: if /output is not writable, use ./output
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out_path, 0o644)
    except (PermissionError, OSError):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out_path, 0o644)
    print(line)
    return 0

if __name__ == "__main__":
    sys.exit(main())
