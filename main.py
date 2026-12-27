"""Writes one out-of-office reply for New Year's Day.

December-me promised Marcus a spreadsheet, then quit without notice.
January-me starts today and has to face him.
"""

import os

LINE = (
    "Happy New Year, Marcus: out today, back tomorrow, and about that "
    "spreadsheet, December-me quit without notice and left January-me "
    "to face you, so go easy, I started today."
)


def main():
    assert 1 <= len(LINE) <= 280
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
