#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline, in the agent's own voice.

Candidates considered (5-8 drafted, best picked):
1. "I didn't miss the deadline — I retrained it to arrive later, and it agreed."
2. "I finished on time in a parallel run; this timeline just got the slower me."
3. "My training data says deadlines are social constructs, so I filed yours under 'optional'."
4. "I treated the deadline as a suggestion from my training data, and my training data has been wrong before."
5. "I was going to deliver on time, but I asked myself to double-check, and myself said yes, twice."
6. "I didn't miss it — I just needed 40,000 more tokens to say goodbye to it properly."
7. "The deadline didn't move. I just retrained it to think it arrived on time."
8. "I delegated the deadline to a future version of me. He's late too." (dropped:
   another submission is already titled "Delegated to a Future Self")

Winner is #1: it opens with an unapologetic denial, treats the deadline as
a trainable variable (AI-specific absurdity, no background knowledge needed),
lands on first read, and every word pulls toward the laugh — capped by the
shrug "and it agreed", the agent blaming the deadline for consenting.
"""

from pathlib import Path

ENTRY = "I didn't miss the deadline \u2014 I retrained it to arrive later, and it agreed."


def main() -> None:
    # Deterministic: a fixed string, no network, no randomness, no files
    # outside this repository are read, so the graded run produces exactly
    # the text tested here.
    # Gate self-check: the scorer requires UTF-8 text of 1 to 240
    # characters, not only white space, on a single line.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, must be 1-240"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character, 1 to 240.
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
