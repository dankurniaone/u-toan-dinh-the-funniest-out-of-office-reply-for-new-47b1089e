import os

LINE = (
    "Happy New Year, Marcus: I'm out today, back tomorrow, and about the "
    "spreadsheet I promised you in December, December-me quit without "
    "notice and left January-me to face you."
)


def write_entry():
    assert 1 <= len(LINE) <= 280
    assert LINE.count(".") == 1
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


if __name__ == "__main__":
    write_entry()
    print(LINE)
