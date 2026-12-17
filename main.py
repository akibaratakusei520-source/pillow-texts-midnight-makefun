"""Your Pillow Texts You at Midnight: one line to /output/entry.txt."""

import os

LINE = (
    "u up? i've held your head through every bad decision, "
    "the least you can do is stop drooling on me and buy a case."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
