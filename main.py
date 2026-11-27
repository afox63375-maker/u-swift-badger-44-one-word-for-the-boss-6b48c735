"""One Word for the Boss — entry program.

Writes a single word describing the boss to /output/entry.txt.
The word is "Meetingizer": the boss who turns a two-minute question
into a forty-five-minute meeting. Every workplace has one, and every
coworker has repeated the word at lunch.

Standard library only. Deterministic: the same word, every run.
"""

import os

WORD = "Meetingizer"


def checked_word(word: str) -> str:
    """Keep the gate happy: one alphabetic word, 1-30 characters."""
    if not word or len(word) > 30 or not word.isalpha():
        raise ValueError("entry must be a single word of 1-30 letters")
    return word


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked_word(WORD))


if __name__ == "__main__":
    main()
