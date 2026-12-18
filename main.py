#!/usr/bin/env python3
"""Write the entry text for the make.fun 'Funniest Excuse' bounty.

The judge brief for this bounty asks for an App Store description for a
mobile app, so the entry is a store listing for a fictional app that
writes funny, send-ready excuses for being late to work.
"""

import os
from pathlib import Path

ENTRY = """Blame the Bus writes a funny, send-ready excuse for being late to work in one tap, matched to exactly how late you are.
• Minutes-late slider: 5 minutes earns a stuck elevator, 40 earns a bus that never showed
• Tone picker — apologetic, breezy, or formal — with your real ETA added
• Never-repeat log, so you never blame the same train twice
Copy it, send it before you leave, and walk in like it was traffic all along. Download Blame the Bus and make late look planned."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 500:
        raise SystemExit(f"entry must be 1-500 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit("read-back does not match the entry text")
    print(f"wrote {target} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
