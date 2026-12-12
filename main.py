"""It Works on My Machine: One Line Excuse.

Writes a single winning excuse line to /output/entry.txt:
one line, 129 characters, UTF-8, no trailing newline.
"""

import os

LINE = (
    "It works on my machine; in prod it met the timezone, "
    "the double-click from the CEO at 3 a.m., "
    "and a cache older than the company."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
