import os

ENTRY = (
    "Spaghetti, butter, parmesan: brown the butter till it smells of hazelnuts, "
    "then emulsify it off the heat with a ladle of starchy pasta water till glossy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
