"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one funny, painful expired-session notice to /output/entry.txt.
The line is built so its sting lands on the final words: the session
expired, the unsaved work did not survive it — and somehow the
deadline did.
"""

from pathlib import Path

ENTRY = "Log in again: your session expired, your unsaved work didn't survive it, and somehow your deadline did."
OUTPUT_PATH = Path("/output/entry.txt")

# Reviser's note, from re-reading this cold: the cruel part is not the
# logout itself, it is the asymmetry — everything the user made vanishes
# on schedule, while the one thing they feared keeps perfect time.
# That is why the length check below matters more than it looks: if the
# line ever grew past the gate, the punchline would be the first casualty.


def _fits_gate(text: str) -> bool:
    """Return True when a candidate line would survive the entry gate."""
    stripped = text.strip()
    return bool(stripped) and "\n" not in text and "\r" not in text and len(text) <= 199


def main() -> None:
    """Validate the entry against the gate, then write it."""
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert _fits_gate(ENTRY), "entry must also pass the reviser's gate helper"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
