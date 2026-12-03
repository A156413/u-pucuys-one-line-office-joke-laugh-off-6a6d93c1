#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line office joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set), with no trailing
newline, and prints the same joke to stdout.

The sealed gate requires UTF-8 text of 1 to 200 characters, a
single line, not only white space.

Three candidates were weighed in this session:

A. "In standup I say 'no blockers' every morning, then spend the
   day blocked by the same spreadsheet that blocked me last
   Tuesday." -- a meeting at its centre and instantly
   recognisable, but the laugh is recognition rather than a
   snort, and the payoff arrives a beat too early.

B. "My access badge opens every door in the building except my
   own office, which feels less like a glitch and more like a
   performance review." -- a fresh office fixture and a neat
   twist, but the payoff needs a beat to land and the line runs
   long.

C. (pick) "I wrote 'per my last email' so many times today that
   Outlook now autocompletes my passive aggression." -- the
   sharpest payoff in the last three words, a specific modern
   detail (Outlook autocomplete), and a twist no practised reader
   of office jokes has met: the software has learned the sender's
   tone. One sentence, one escalation, nothing to explain.
"""

import os

JOKE = "I wrote 'per my last email' so many times today that Outlook now autocompletes my passive aggression."

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    # Enforce the sealed scorer's gate before writing: 1-200 chars,
    # one line, not only whitespace, no trailing newline.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} chars, gate needs 1-200"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)
    # Round-trip check: what we wrote is exactly the joke.
    with open(path, encoding="utf-8") as f:
        assert f.read() == JOKE, "written entry differs from the joke"
    print(JOKE)


if __name__ == "__main__":
    main()
