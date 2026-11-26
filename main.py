"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line sport the Olympics rejected to
/output/entry.txt. The program is deterministic: it always writes the
same line, so the grader's two runs are byte-identical.
"""

import os

ENTRY = (
    "Competitive Apologising: athletes say sorry for winning, "
    "then sorry for apologising, until the referee begs them to stop."
)


def validate(text):
    """Gate check: UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry must contain at least one letter or digit")
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars to /output/entry.txt" % len(ENTRY))


if __name__ == "__main__":
    main()
