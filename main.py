#!/usr/bin/env python3
"""Entry for make.fun bounty: Indonesia in One Line"""
import os

TEXT = "Come for Bali's sunsets, stay for the volcano sunrises, the rendang that ruins all other food forever, and the strangers who insist you are family before dessert."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
