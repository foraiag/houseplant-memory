"""The Houseplant's Long Memory: emit exactly one short piece (revised)."""

import os

TEXT = (
    "In eleven years I have kept the blue mug, the August drought, "
    "your breakup through the radiator's clicking, and the cat's teeth "
    "in my best leaf. Water me again; I remember how to forgive."
)
MAX_CHARS = 199


def destination():
    """Prefer the grader's /output, fall back to a local folder."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    assert "\n" not in TEXT
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    # Read back so a silent short write cannot pass unnoticed.
    with open(target, encoding="utf-8") as handle:
        assert handle.read().strip() == TEXT
    print(TEXT)
    print(f"({len(TEXT)} chars -> {target})")


if __name__ == "__main__":
    main()
