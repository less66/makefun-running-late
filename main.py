"""Write the one-line running-late excuse to the output file."""

import os

LINE = (
    "Sorry — my cat sat on my phone, unlocked it with his face, and "
    "snoozed every alarm I own. He regrets nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
