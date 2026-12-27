"""Out-of-office entry writer.

Running this module stores the single competition sentence in
/output/entry.txt so the grader can pick it up from a fixed place.
"""

from pathlib import Path

# The one sentence this entry submits. Kept as a module constant so
# there is exactly one place to read or adjust the wording.
ENTRY_TEXT = (
    "I'm out of office for New Year's Day, so this auto-reply forwards "
    "every 'quick question' to Marcus, who sent me 63 in December and "
    "has already booked yours as a 6am January 2 meeting titled 'Quick' "
    "with you presenting."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text):
    """Check that *text* is a single sentence of an acceptable length.

    Raises ValueError with a plain explanation when a rule is broken,
    and returns the text unchanged when everything looks fine.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry text must not be empty")
    if not 1 <= len(cleaned) <= 280:
        raise ValueError(
            f"entry text must be 1-280 characters, got {len(cleaned)}"
        )
    if not cleaned.endswith("."):
        raise ValueError("entry text must end with a period")
    body = cleaned[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError(
                f"entry text must be one sentence; found {mark!r} inside it"
            )
    return cleaned


def write_entry(text, destination=OUTPUT_PATH):
    """Write *text* to *destination*, creating parent folders first."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def main():
    """Write the entry sentence and echo it for a quick sanity check."""
    checked = validate_entry(ENTRY_TEXT)
    written_to = write_entry(checked)
    print(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} characters to {written_to}")


if __name__ == "__main__":
    main()
