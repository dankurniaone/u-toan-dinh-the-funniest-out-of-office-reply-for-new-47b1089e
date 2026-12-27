import os

LINE = (
    "Happy New Year, Marcus: I'm out today and back tomorrow, and if this "
    "is about the spreadsheet I promised in December, December-me has quit "
    "without notice and left January-me no forwarding address."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for target in (out_dir, "/output", "./output"):
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
