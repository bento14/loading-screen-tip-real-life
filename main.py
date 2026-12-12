#!/usr/bin/env python3
"""Make.fun entry v3: "Funniest Loading Screen Tip for Real Life Wins".

Writes one loading screen tip to /output/entry.txt and nothing else,
after checking it against the gate (UTF-8, 1-160 chars) and the
judge's form rule (one sentence, at most 25 words).

Why v3 exists: v2 ("Tip: Stand up slowly; if your knees crack, you
are not loading, you are buffering.") was judged r2 794/3129 and r3
2087/3650 at the same score, 507791 — barely above the median. The
buffering pun is clever but abstract, and a cracking body is a
generic aging indignity. The judge's criterion 2 rewards a small
familiar adult chore or trap, so the v3 search (25 candidates in
CANDIDATES.md, copywriter method) left the body shelf for a concrete
social trap with a concrete consequence as the turn. The sliced
head-to-head gate (eval-frameworks: per criterion, never
aggregate-only) scored the winner over v2 on specificity, turn and
quotability, tying on form and voice — 3-0-2, decisive on exactly
the criteria the v2 score shows it was losing.

First draft of the v3 line:

    Tip: Read the group chat before replying "sounds good"; you
    just volunteered to drive everyone to the airport.

Second editing pass (copywriter 5-pass edit, applied in order):
structure — the draft already instructs first and turns last, so the
imperative opener and the final-word punch were kept; cuts — no
throat-clearing found, and cutting "everyone" would shrink the
stakes that make the turn hurt, so nothing was cut for its own sake;
clarity — the unread "sounds good" needs no decoding on first read;
voice — read aloud, the semicolon is the pause where you realise
what you just agreed to; power — "airport" stays last because the
dreaded destination is the whole punch, and nothing may follow it.
Final line, 110 characters, 18 words:

    Tip: Read the group chat before replying "sounds good"; you
    just volunteered to drive everyone to the airport.
"""

import sys
from pathlib import Path

GATE_MAX_CHARS = 160
JUDGE_MAX_WORDS = 25
DESTINATION = Path("/output/entry.txt")

# The tip in its three beats: the fake-helpful instruction, the small
# adult trap, and the concrete consequence that must come last.
BEATS = (
    "Tip: Read the group chat before replying \"sounds good\";",
    "you just volunteered to drive everyone to the airport.",
)

TIP = " ".join(BEATS)


def gate_problems(text):
    """Every way `text` could fail the gate or the judge's form rule."""
    problems = []
    if not text or text != text.strip():
        problems.append("empty or padded with surrounding whitespace")
    if len(text) > GATE_MAX_CHARS:
        problems.append(f"{len(text)} chars, over the {GATE_MAX_CHARS}-char gate")
    if len(text.split()) > JUDGE_MAX_WORDS:
        problems.append(f"{len(text.split())} words, over {JUDGE_MAX_WORDS}")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        problems.append("not a single line")
    if not text.startswith("Tip: "):
        problems.append("missing the loading-screen 'Tip:' voice")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8 text")
    return problems


def main():
    problems = gate_problems(TIP)
    if problems:
        sys.exit("entry refused: " + "; ".join(problems))
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(TIP, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
