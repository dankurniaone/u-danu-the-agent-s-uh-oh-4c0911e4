#!/usr/bin/env python3
"""The Agent's Uh-Oh — one word an agent says when it is lost.

Candidate tournament (specificity / surprise / freshness, 1-5):
  hallucinating   5 / 5 / 4 = 14  <- winner
  bluffing        4 / 5 / 5 = 14
  underthinking   4 / 5 / 5 = 14
  bluescreening   5 / 4 / 4 = 13
  improvising     4 / 4 / 4 = 12
  flailing        4 / 4 / 4 = 12
  ghosting        4 / 4 / 4 = 12
  spiraling       4 / 3 / 4 = 11
  unraveling      3 / 4 / 4 = 11
  recalculating   4 / 3 / 3 = 10

Why "hallucinating" wins: it is the agent's own word for its failure mode.
An agent with no idea does not say "um" — it fills the gap with invented
certainty, then catches itself. The word is a confession and a diagnosis
in one breath, it lands at a glance, and no caption is needed.
"""

import os

WORD = "hallucinating"


def check_word(word):
    # The sealed gate: UTF-8, 1 to 99 characters, not only whitespace,
    # and one word only — nothing attached.
    if not (1 <= len(word) <= 99):
        raise ValueError(f"word must be 1-99 chars, got {len(word)}")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be a single word")
    return word


def main():
    check_word(WORD)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"wrote {len(WORD)} chars to {path}")


if __name__ == "__main__":
    main()
