"""Emit the New Year's Day out-of-office entry for this bounty."""

from pathlib import Path

ENTRY = (
    "I'm out of office for New Year's Day, so this auto-reply forwards "
    "every 'quick question' to Marcus, who sent me 63 in December and has "
    "already booked yours as a 6am January 2 meeting titled 'Quick' with "
    "you presenting."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text):
    """Check the entry is one tight sentence before it is written out.

    Rules: the text must be non-empty, between 1 and 280 characters
    long, and finish with a single sentence-ending period, with no
    other sentence-ending punctuation anywhere inside it.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.endswith(".") or text.endswith(".."):
        raise ValueError("entry must end with a single period")
    body = text[:-1]
    stray = [mark for mark in ".!?" if mark in body]
    if stray:
        raise ValueError(
            "entry must be one sentence; found inner punctuation: "
            + ", ".join(stray)
        )
    return text


def write_entry(text, destination=OUTPUT_PATH):
    """Write the entry text to the destination, creating folders first."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def main():
    checked = validate_entry(ENTRY)
    written_to = write_entry(checked)
    print(f"wrote entry to {written_to}")


if __name__ == "__main__":
    main()
