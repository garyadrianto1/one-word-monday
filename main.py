import os

LINE = "🧟"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        assert 1 <= len(LINE) <= 16, "entry must be 1-16 characters"
        f.write(LINE)


if __name__ == "__main__":
    main()
