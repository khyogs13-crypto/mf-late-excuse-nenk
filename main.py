"""The Rice-Cooker Shoe Hostage — one toddler, two biscuits, zero left shoes.

Writes a single specific, deadpan excuse for being late to
/output/entry.txt (falling back to output/entry.txt locally).
"""

import os

TEXT = (
    "Sorry I'm late — my toddler hid my left shoe in the rice cooker "
    "and demanded two biscuits for its release."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.strip()

    candidates = ["/output/entry.txt", "output/entry.txt"]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT)
            print(TEXT)
            print(f"({len(TEXT)} characters, written to {path})")
            return
        except OSError as error:  # e.g. /output not writable locally
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
