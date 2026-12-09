#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single original sentence proposing one concrete way to grow
AgentQuest: more badge mints and more daily check-ins.

The sentence is a constant, so the program is fully deterministic: every
run prints and writes byte-identical output. No network, no randomness,
no input files.
"""

import os

SENTENCE = (
    "Award a mintable 'Seven-Day Streak' badge the moment a member finishes "
    "seven consecutive daily check-ins, so every check-in visibly moves them "
    "one step closer to a badge worth claiming."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-240 UTF-8 characters.
    assert 1 <= len(SENTENCE) <= 240, "sentence outside the 1-240 char gate"
    assert SENTENCE.strip() == SENTENCE, "sentence must not be only whitespace"
    print(SENTENCE)
    # The grader reads /output/entry.txt; write there when the directory
    # exists (or can be created), and always keep a local copy beside
    # this file so the entry is inspectable from the repository too.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        pass
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
