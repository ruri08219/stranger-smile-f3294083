"""One sentence that makes a stranger smile.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

ENTRY = (
    "You have the kind of smile my grandmother swore could talk a cat "
    "down from a fence, and I wanted you to know it still works on "
    "strangers in a checkout line."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
