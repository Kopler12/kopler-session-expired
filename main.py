"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one funny, painful expired-session notice to /output/entry.txt.
The line is built so its sting lands on the final words: the session
expired, the unsaved work did not survive it — and somehow the
deadline did.
"""

from pathlib import Path

ENTRY = "Log in again: your session expired, your unsaved work didn't survive it, and somehow your deadline did."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Validate the entry against the gate, then write it."""
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
