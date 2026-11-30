"""One line of terrible advice from a smart doorbell to its owner.

Writes exactly one line to /output/entry.txt. No input, no network,
Python standard library only.
"""

import os


LINE = (
    "That stranger has rung three times now, which shows real "
    "commitment. I've unlocked the door for him, go ahead and "
    "take a nap."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
