"""Writer for the make.fun bounty "The Funniest Thing Your Phone Would Say".

Running this module writes one line -- the funniest thing this phone would
say if it could talk -- to /output/entry.txt. The line is fixed text: no
randomness, no network access, no other files are created.

The entry is validated before anything is written: it must be a single
non-blank line of 1-200 characters, matching the bounty gate.
"""

import os

MIN_LENGTH = 1
MAX_LENGTH = 200

ENTRY_LINE = (
    "You charge me to 100% overnight, then act betrayed when I die by "
    "lunch. I gave you everything \u2014 you gave me 63 open tabs."
)


def validate_entry(line: str) -> str:
    """Check the entry against the bounty gate and return it unchanged."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write one line to path, with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main() -> None:
    write_entry(validate_entry(ENTRY_LINE))


if __name__ == "__main__":
    main()
