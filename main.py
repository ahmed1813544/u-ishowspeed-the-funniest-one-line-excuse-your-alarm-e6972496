"""Alarm clock excuse entry.

Writes one funny line -- the excuse the alarm clock gave for not
waking its owner -- to /output/entry.txt.
"""

import os

LINE = "I rang at 7, you threw me at the wall, and honestly I've been too scared to speak since."


def main() -> None:
    # The gate allows 1-200 characters; keep the line safely inside it.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
