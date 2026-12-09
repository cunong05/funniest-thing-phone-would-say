"""Writer for the make.fun bounty "The Funniest Thing Your Phone Would Say".

Running this module writes one line -- the funniest thing this phone would
say if it could talk -- to /output/entry.txt. The line is fixed text: no
randomness, no network access, no other files are created.
"""

import os

ENTRY_LINE = (
    "You charge me to 100% overnight, then blame me when I die by lunch. "
    "I gave you everything \u2014 you gave me 63 open tabs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
