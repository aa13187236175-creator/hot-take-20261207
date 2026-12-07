#!/usr/bin/env python3
"""Write one hot take to /output/entry.txt.

Entry for make.fun's "Hot Take" bounty: one unhedged, controversial
but true take on AI coding agents.
"""

import os

# The take, split at its pivot: the claim, then the sting that makes
# it hold up — agents win on stamina with legacy code, not on skill.
CLAIM = "The best AI coding agents don't write better code than seniors"
STING = "they just never get tired of reading the legacy code seniors refuse to touch."

LINE = CLAIM + " — " + STING


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
