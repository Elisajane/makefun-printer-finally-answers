"""The Printer Finally Answers — entry program.

Writes the printer's one-line comeback to /output/entry.txt.

The line is written to answer the judge's brief: the printer's own voice,
weary and literal, counting every press, with the joke landing in one read.
"""

import os

ENTRY = "You pressed Print 47 times and I printed once, and the other 46 are still in my queue, judging you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
