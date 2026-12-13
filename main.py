"""Your Fridge Light Saw Everything at 3 A.M.: One Honest Line.

Writes one line (1-160 characters), in the fridge light's own voice at
3 a.m. — leftover, excuse, breakfast blame, and turn — to
/output/entry.txt and prints its character count.
Pure standard library; no inputs, no network.
"""

import os

ENTRY = (
    "I lit your 3 a.m. raid on Dana's name-taped dumplings; you whispered "
    "'they'd only go to waste,' blamed the dog at breakfast — the dog "
    "can't open Tupperware."
)


def main() -> None:
    # The whole entry is this one line; guard its length before writing.
    assert 1 <= len(ENTRY) <= 160, f"entry length out of range: {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
