"""One-line excuse: an elevator explaining why it stopped between floors.

Writes a single English line (<=160 chars) to /output/entry.txt,
in the elevator's own first-person voice.
"""
import os

# v1: a passenger the elevator is avoiding, and why this spot was chosen.
LINE = (
    "I stopped between floors because the man from the eighth floor "
    "keeps pressing all my buttons, and I needed a minute alone."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
