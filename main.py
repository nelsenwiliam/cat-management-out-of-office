#!/usr/bin/env python3
"""Write one cat out-of-office auto-reply line to the entry output.

Pure standard library. The grader runs this file and reads
/output/entry.txt; local runs may redirect the output with
OUTPUT_PATH or MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = (
    "Out of office: my human is on vacation and left me in charge. "
    "Your email has been reviewed, sat on, and rescheduled for after "
    "my nap. \u2014 Management (the cat)"
)


def output_path():
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
