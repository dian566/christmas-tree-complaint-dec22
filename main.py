"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "Watered twice since Dec 1, lights strobing in my face, "
    "Grandma's heaviest ornament on my weakest branch, star drilling "
    "my skull all night — I know where the good presents are hidden. Bribe me."
)


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8 text, 1-200 characters, one line, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("complaint must be a single line without tabs")
    if entry != entry.strip():
        raise ValueError("complaint must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} characters; limit is 200")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
