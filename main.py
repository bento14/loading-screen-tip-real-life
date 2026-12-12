#!/usr/bin/env python3
"""Make.fun entry v3 (reviser pass): Funniest Loading Screen Tip.

One tip, written to /output/entry.txt and nothing else.

Why this line replaced v2: v2's cracking-knees / buffering pun sat
barely above the median (r2 794/3129, r3 2087/3650, score 507791).
Criterion 2 wants a small familiar adult trap, not a generic aging
indignity, and criterion 3 wants a clean turn. So the copywriter
search (25 candidates, CANDIDATES.md) moved to a social trap: the
unread group chat. The eval-frameworks sliced gate scored this line
over v2 on specificity, turn and quotability, tying form and voice
(3-0-2). That verdict stands; this reviser pass does not touch the
line, it rebuilds the code around it so the structure mirrors the
joke: instruction first, trap in the middle, consequence last.

Reviser restructure, step one: the old BEATS tuple hid the joke's
anatomy. Below, the parts are named for what they do, and assembly
is an explicit function instead of a bare join, so a future editor
can see which words are load-bearing before changing any.

Reviser pass, step two (validator): the first validator only checked
the gate. That is not enough — a careless edit could keep the gate
green while killing the joke (moving "airport" off the end, dropping
the quotes around "sounds good", losing the semicolon pause). So the
validator below is split into small named checks and now also guards
those three load-bearing beats. Final line, 110 chars, 18 words:

    Tip: Read the group chat before replying "sounds good"; you
    just volunteered to drive everyone to the airport.
"""

import sys
from pathlib import Path

GATE_MAX_CHARS = 160
JUDGE_MAX_WORDS = 25
DESTINATION = Path("/output/entry.txt")

# Named parts, in reading order. The semicolon is the pause where
# you realise what "sounds good" just agreed to; "airport" must be
# the final word because the dreaded destination is the punch.
INSTRUCTION = 'Tip: Read the group chat before replying "sounds good";'
CONSEQUENCE = "you just volunteered to drive everyone to the airport."


def assemble(instruction=INSTRUCTION, consequence=CONSEQUENCE):
    """Join the two halves with exactly one space, no padding."""
    return f"{instruction} {consequence}"


TIP = assemble()


def _form_problems(text):
    """Gate + judge form rule: length, one line, one sentence, voice."""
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


def _beat_problems(text):
    """The joke's load-bearing beats; gate-green is not joke-alive."""
    problems = []
    if '"sounds good";' not in text:
        problems.append('quoted "sounds good" + semicolon pause missing')
    if not text.endswith("to the airport."):
        problems.append('"airport" must stay the final word (the punch)')
    if "group chat" not in text or "volunteered" not in text:
        problems.append("trap (group chat) or turn (volunteered) missing")
    return problems


def gate_problems(text):
    """All problems: form first, then the beats that make it funny."""
    return _form_problems(text) + _beat_problems(text)


def main():
    problems = gate_problems(TIP)
    if problems:
        sys.exit("entry refused: " + "; ".join(problems))
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(TIP, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
