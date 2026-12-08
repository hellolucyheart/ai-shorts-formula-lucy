#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention (make.fun).

Writes one compact, repeatable AI Shorts formula (276 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The formula locks three things another creator can rerun tomorrow:
1. HOOK (first 2 seconds): the exact opening frame, first spoken /
   on-screen line, and the open loop it plants.
2. CAPTIONS: word-by-word bold white captions, yellow on money and
   timestamps, placed low-center — no guessing which words pop.
3. RETENTION: a second-by-second beat map for the 30-second example
   Short "I Let My AI Farm a Testnet While I Slept" — re-hooks at
   02:00 / 03:30 / 05:00, one failure beat, balance reveal, and a
   loop question at 27-30s that pays off the hook and tees up the
   next Short in the series — every Short ends on the question the
   next one answers, so the three locks (hook, caption, retention)
   carry over unchanged from one Short to the next.

Tool chain is pinned so the formula reruns identically tomorrow:
CapCut auto-captions + ElevenLabs voice, 1080x1920 vertical at 30fps.

Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
Python standard library only; no network access.
"""

import os
import sys

ENTRY = (
    "HOOK 0-2s: alarm 06:00, 'My AI farmed while I slept', voice "
    "'It made money overnight.' CAPS: word-by-word bold white, "
    "yellow $/times, low-center. BEATS: 0-2 hook, 2-12 log "
    "02:00/03:30/05:00, 12-20 1 failure, 20-27 balance, 27-30 loop "
    "Q. CHAIN: CapCut+ElevenLabs, 1080x1920/30."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Gate: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %s (%d characters)" % (out_path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
