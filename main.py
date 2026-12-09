#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry: one punchline, <=140 chars."""

import os

ENTRY = "Our Wi-Fi password is my ex's birthday \u2014 free internet and a monthly reminder, and every guest types it wrong out of respect."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
