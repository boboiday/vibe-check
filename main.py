#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe of this very repo.

The whole codebase is a single file. Its only helper is bless_the_line,
which does nothing but hand the joke over -- and it still takes the credit.
"""

import os

LINE = "This codebase is a single Python file that keeps its whole personality in a helper called bless_the_line, which returns the joke and immediately takes the credit."


def bless_the_line(line):
    # One job, zero effort, full credit -- the way it likes it.
    return line


def main():
    line = bless_the_line(LINE)
    print(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
