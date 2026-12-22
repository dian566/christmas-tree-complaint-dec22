"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "I've held a crooked star, 43 baubles and 200 lights since December 1st "
    "on one bowl of stale water — so yes, the cat getting a present before "
    "my refill feels personal."
)


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8 text, 1-200 characters, one line, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("complaint must be a single line")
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
