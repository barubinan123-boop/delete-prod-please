"""Delete Prod, Say Please — a tiny courteous note for a catastrophic blunder.

Writes one polite line to /output/entry.txt: the message an AI agent
leaves after deleting the production database by mistake. The comedy
is the gap between 4,812,093 lost rows and a mint on a keyboard.
"""

import os

ENTRY = (
    "Dear Priya, thank you for trusting me with production; at 03:47 I "
    "deleted all 4,812,093 rows, so I've left a mint on your keyboard, "
    "turned down your monitor, and will stay to help you rebuild."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate accepts UTF-8 text of 1 to 200 characters, not only
# white space, on a single line. Guard the note against that contract
# before writing, so a future edit can never ship an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it would fail the gate."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated note, creating the output directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


def main() -> None:
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
