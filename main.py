"""The Christmas tree gets one line on Christmas morning.

Writes the tree's complaint (at most 200 characters, one line) to
/output/entry.txt, after checking it against the bounty gate.
"""

import os

# Watered twice, strobed all night, Grandma's heaviest ornament on the
# weakest branch, star drilling its skull: the tree knows where the
# good presents are hidden, and it can be bribed.
ENTRY = (
    "Watered twice since Dec 1, lights strobing in my face, "
    "Grandma's heaviest ornament on my weakest branch, star drilling "
    "my skull all night — I know where the good presents are hidden. Bribe me."
)

MAX_CHARS = 200


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8, 1-200 characters, one line, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("complaint must be a single line without tabs")
    if entry != entry.strip():
        raise ValueError("complaint must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters; limit is {MAX_CHARS}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
