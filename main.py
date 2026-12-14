"""The Rice-Cooker Shoe Hostage — one toddler, two biscuits, zero left shoes.

Writes a single specific, deadpan excuse for being late to
/output/entry.txt (falling back to output/entry.txt locally).
"""

from pathlib import Path

TEXT = (
    "Sorry I'm late — my toddler hid my left shoe in the rice cooker "
    "and demanded two biscuits for its release."
)

MAX_LENGTH = 200
OUTPUT_CANDIDATES = (Path("/output/entry.txt"), Path("output/entry.txt"))


def validate(text: str) -> None:
    """Enforce the one-liner gate: non-empty, single line, <= 200 chars."""
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry text is {len(text)} chars, limit is {MAX_LENGTH}")


def write_entry(text: str) -> Path:
    """Write the entry to the first writable candidate path."""
    last_error: OSError | None = None
    for path in OUTPUT_CANDIDATES:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            # Read back so a truncated or re-encoded write fails loudly
            # here instead of silently submitting a corrupted entry.
            if path.read_text(encoding="utf-8") != text:
                raise OSError(f"read-back mismatch for {path}")
            return path
        except OSError as error:  # e.g. /output not writable locally
            last_error = error
    assert last_error is not None
    raise last_error


def main() -> None:
    validate(TEXT)
    written_to = write_entry(TEXT)
    print(TEXT)
    print(f"({len(TEXT)} characters, written to {written_to})")


if __name__ == "__main__":
    main()
