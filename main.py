#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line of bio text to <OUTPUT_DIR>/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

BIO = (
    "I clean at 3 a.m., I know where every crumb hides, "
    "and I crawl home to my dock at 2%. "
    "Swipe right \u2014 I literally cannot leave you."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
