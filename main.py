#!/usr/bin/env python3
"""Write the pillow's alibi entry."""

import os

ENTRY = (
    "Your Honor, I held his head for eight hours — if he wanted a "
    "7 a.m. hero, he shouldn't have hired a marshmallow as his alarm clock."
)


def main() -> None:
    if len(ENTRY) > 160:
        raise ValueError("Entry exceeds the 160-character limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
