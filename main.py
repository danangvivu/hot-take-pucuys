#!/usr/bin/env python3
"""Hot Take — writes one unhedged sentence, the builder's most controversial
but true take on AI coding agents, to /output/entry.txt.

Quality gate (see improvement-notes.md): specific name/number/place
(Claude, 400 lines/hour, 300 lines, production, Friday night) + a second
twist acted by a HUMAN (Lesson 70: I fire the junior, I delete the lines);
beat 2 is a verifiable concrete consequence, not abstract psychology
(Lesson 104); the speaker LOSES a visible thing at the final beat — his
Friday night deleting 300 lines from production (Lesson 114); the final
beat is an ACTION with a visible consequence, not an opinion (Lesson 120);
no reset of the premise (Lesson 132b); the human's opening act is a
deliberate decision, the agent is context, never the actor of beat 1
(Lessons 132c/135); the speaker is a human who feels the loss (Lesson 119).
117 chars, one scene, one sentence, no hedging.
"""

import os

ENTRY = (
    "I fired my junior for Claude writing 400 lines an hour, "
    "then spent Friday night deleting 300 of them from production."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
