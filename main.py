"""The cat's one-line resignation: writes one letter, 25 words max, to /output/entry.txt."""
import os

# The real friction: kibble round the edge, a bare patch in the middle, reported by yowl.
LETTER = "Please accept my resignation, effective immediately: the bowl is visibly empty in the middle, as reported at 4:00, 4:20 and 5:05 a.m. —Biscuit"

MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    text = LETTER.strip()
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
