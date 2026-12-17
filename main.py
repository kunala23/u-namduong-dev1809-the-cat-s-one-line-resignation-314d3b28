import os

TEXT = "Dear Management, I resign effective immediately: 6 a.m. yowling was unpaid overtime, and the litter box was never in my contract."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
