#!/usr/bin/env python3
"""Make.fun entry v2: "Funniest Loading Screen Tip for Real Life Wins".

Writes one loading screen tip to /output/entry.txt and nothing else,
after checking it against the gate (UTF-8, 1-160 chars) and the
judge's form rule (one sentence, at most 25 words).

Why v2 exists: v1 ("Tip: Stop checking the fridge for inspiration;
the leftovers have seen your face three times tonight.") was judged
r1 1360/2394 at 488360, below the median. The fridge ritual is a
crowded scene and its turn is soft. The v2 search (25 candidates in
CANDIDATES.md, copywriter method) left the kitchen/laundry shelf for
a bodily indignity, and the sliced head-to-head gate (eval-frameworks:
per criterion, never aggregate-only) scored the winner over v1 on
form, specificity, turn and quotability, tying only on voice.

First draft of the v2 line:

    Tip: If your knees crack when you stand up, you are not loading
    anymore, you are buffering.

Second editing pass (copywriter 5-pass edit, applied in order):
structure — a loading tip instructs first and turns last, so the
conditional opener was rebuilt as the imperative "Stand up slowly;"
with the turn moved to the final word; cuts — "when you" and
"anymore" were throat-clearing and went (89 -> 82 chars); clarity —
knees cracking on standing needs no decoding on a first read;
voice — read aloud, the semicolon is the stand-up itself and the
last comma is the beat before the punch; power — "buffering" is
kept last because that single word is the whole joke, and it makes
the tip literally about loading, which no fridge line can claim.
Final line, 82 characters, 15 words:

    Tip: Stand up slowly; if your knees crack, you are not
    loading, you are buffering.
"""

import sys
from pathlib import Path

GATE_MAX_CHARS = 160
JUDGE_MAX_WORDS = 25
DESTINATION = Path("/output/entry.txt")

# The tip in its three beats: the fake-helpful instruction, the small
# adult indignity, and the one-word turn that must come last.
BEATS = (
    "Tip: Stand up slowly;",
    "if your knees crack,",
    "you are not loading, you are buffering.",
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
