"""One-line excuse: an elevator explaining why it stopped between floors.

Writes a single English line (<=160 chars) to /output/entry.txt,
in the elevator's own first-person voice.
"""
import os

# v3 (final): drop the generic break joke; one petty grudge (the stroller
# wedged in the doors daily, for gossip) and the punchline lands last.
LINE = (
    "I stopped between 6 and 7 on purpose: the woman from 7 wedges my "
    "doors daily with her stroller to finish her gossip, so now she can "
    "finish it with no signal."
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
