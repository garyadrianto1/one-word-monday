import os


def main():
    word = "Boulder"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(word) <= 16
    with open(path, "wb") as fh:
        fh.write(word.encode("utf-8"))


if __name__ == "__main__":
    main()
