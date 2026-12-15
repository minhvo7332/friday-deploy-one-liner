"""One Line, Real Pain: Deploying on a Friday.

Writes exactly one original, funny line about deploying code on a Friday
to /output/entry.txt (1-140 characters, UTF-8, single line).
"""

import os

LINE = (
    "Friday 17:59 deploy: 40,000 customers, one rollback, "
    "and Dave on call alone with a pager and a prayer."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
