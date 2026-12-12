"""The Houseplant's Long Memory: one passive-aggressive note (optimized)."""

import os

TEXT = (
    "No need to water me now; I've made drooping a hobby, and my crisp "
    "brown edges really complete the look you chose for me."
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
