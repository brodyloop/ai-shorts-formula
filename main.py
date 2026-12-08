#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the winning formula text to /output/entry.txt.
"""

import os

MAX_CHARS = 280

ENTRY_TEXT = (
    "HOOK 0-2s: alarm 06:00, wallet up, 'My AI traded while I slept?' "
    "CAP: word-by-word, bold yellow key words, bottom-centre. "
    "BEATS: 02:00 buy, 03:30 sell, 05:00 dip, re-hook 'then it broke', "
    "25s balance now, 28s 'red day tomorrow?' "
    "TOOLS: CapCut+ElevenLabs, 9:16 30fps, cut/3s."
)


def main():
    # The bounty gate rejects entry.txt over 280 chars, so fail loudly
    # here instead of shipping an invalid entry.
    if not ENTRY_TEXT.strip():
        raise SystemExit("entry text must not be blank")
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(ENTRY_TEXT)} chars, over the {MAX_CHARS} limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
