#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula entry text to /output/entry.txt (see resolve_out_path).
Stdlib only. Run: python3 main.py
"""

import os
import sys

ENTRY_HOOK = """THE AI SHORTS FORMULA -- LOCK HOOK, CAPTION & RETENTION
A rerunnable system. Shoot it tomorrow with only a phone and CapCut.

1. HOOK -- THE FIRST 2 SECONDS
Opening frame (exact): face fills 70% of the vertical frame, eyes on lens,
phone 30 cm away, 1.2x punch-in, no intro logo, no "hey guys".
First spoken line (say verbatim, on camera):
"Stop [X] -- here's the [Y] nobody tells you."
First on-screen line (same words, word-by-word captions, appears at 0.0s):
"Stop [X] --"
Open loop (end the hook with an unanswered question or a withheld number):
"...and the third one is the one that actually works."
Filled example: "Stop posting daily -- here's the one upload schedule
nobody tells you. The third rule is the one that actually works."
Rule: if the first 2 seconds do not name a pain AND promise a secret,
reshoot. Never start with your name, a greeting, or context.

2. CAPTION SYSTEM
Style: word-by-word captions, 1-3 words on screen at a time, synced to speech.
Font: bold sans-serif (Montserrat ExtraBold or Anton), ALL CAPS,
size 64-72 pt on a 1080x1920 canvas, white text with 6 px black stroke,
centered at 62% height (just below the chin, never over the mouth).
Highlight: exactly one keyword per sentence in yellow (#FFD60A) -- the
payoff word only (e.g. "DAILY", "SCHEDULE", "WORKS"). Never highlight
more than one word per line.
Line captions only for quotes longer than 8 words; otherwise always
word-by-word. Punctuation: no commas on screen; cut the caption on the
spoken beat, not on grammar.
Example caption line (filled, as it appears frame by frame):
"STOP" -> "POSTING DAILY" -> "HERE'S THE ONE" -> "UPLOAD SCHEDULE"
(SCHEDULE in yellow) -> "NOBODY TELLS YOU."
"""

ENTRY_RETENTION = """3. RETENTION -- RE-HOOK EVERY 5 SECONDS
Pattern: hook (0-2s) -> payoff 1 (2-7s) -> micro re-hook (7s) ->
payoff 2 (7-12s) -> re-hook -> payoff 3 -> CTA.
Re-hook templates (rotate, use verbatim):
"But here's the part everyone skips --"
"Wait, it gets worse --"
"And the third one changes everything --"
Visual cut rule: new angle, zoom, or B-roll every 2-3 seconds; never
hold one static shot longer than 3 seconds. B-roll = hands, screen
recording, or the result on screen -- never stock filler.
Pacing: cut every silence longer than 0.3 s; target 150-170 words
per minute spoken.
Retention checkpoint: at 5s the viewer must know the topic AND be
missing one answer; at 15s they must have received one payoff and
still be owed one more.

4. CLOSING CTA + LOOP-BACK
Last 3 seconds (verbatim): "Follow for part 2 -- I post the [Y]
every [day]."
Loop-back: end on the same visual as the opening frame and repeat the
hook's first three words ("Stop posting daily --") so the video loops
seamlessly and replays read as a new watch.

5. PRE-UPLOAD CHECKLIST (all must be yes)
- Hook names a pain + a secret? yes/no
- One yellow keyword per sentence, no more? yes/no
- A cut or B-roll every 3 s or less? yes/no
- CTA + loop-back recorded? yes/no
If any answer is no, fix it before uploading. That is the whole formula.
"""

REQUIRED_SECTIONS = (
    "1. HOOK",
    "2. CAPTION SYSTEM",
    "3. RETENTION",
    "4. CLOSING CTA",
    "5. PRE-UPLOAD CHECKLIST",
)


def build_entry():
    """Assemble the entry from its two halves and validate structure."""
    text = ENTRY_HOOK + ENTRY_RETENTION
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        raise ValueError("entry missing sections: " + ", ".join(missing))
    if "Stop posting daily" not in text:
        raise ValueError("entry missing the filled hook example")
    return text


ENTRY = build_entry()


def entry_char_count():
    """Character count of the final entry text (for SUBMIT-README)."""
    return len(ENTRY)


def resolve_out_path():
    """Resolve where entry.txt goes.

    ENTRY_OUT (file -> write directly; dir -> entry.txt inside) takes
    precedence, then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then
    cwd/entry.txt as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    return "/output/entry.txt"


def write_entry(path):
    """Write ENTRY to path, creating parent dirs; fall back to cwd."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        return fallback
    return path


def main():
    if not ENTRY.strip():
        print("error: entry text is empty", file=sys.stderr)
        return 1
    out_path = resolve_out_path()
    written = write_entry(out_path)
    sys.stdout.write(ENTRY)
    if not ENTRY.endswith("\n"):
        sys.stdout.write("\n")
    print("wrote: " + written, file=sys.stderr)
    print("chars: %d" % entry_char_count(), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
