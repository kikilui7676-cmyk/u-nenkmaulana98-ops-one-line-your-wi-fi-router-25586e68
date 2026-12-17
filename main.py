import os

ENTRY = "I don't crash at the worst moment; I crash when the upstairs microwave reheats salmon at 11:47, and I've protected its secret for three years.\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
