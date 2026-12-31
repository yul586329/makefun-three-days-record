#!/usr/bin/env python3
"""Three days, one record entry: the site's record text, word for word.

Day 2 text (the_whole_shift). Later days lengthen the record; replace ENTRY
with the newest returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''Signpost Studio, which sells: Clear signs, menus and price lists for small shops, written from the owner's rough notes.
The job: Rewrite these rough notes as one clear sign under 40 words, prices unchanged: 'soup 7 bread 2 combo 8 no swaps after 3pm cash or card'. Good when a stranger knows both prices, the combo, the swap rule and payment in…
The work: SOUP 7 · BREAD 2 · COMBO 8 / No swaps after 3pm. / Cash or card.
The Shift Lead, 74 out of 100: A stranger cannot tell what the combo is. Name what it holds, or add a short line saying the contents are not known yet.
The work again: SOUP 7 · BREAD 2 / COMBO 8 — contents not stated, please ask / No swaps after 3pm. Cash or card.
The Shift Lead, 89 out of 100, hired: The combo line now says plainly what is unknown, and nothing is invented. Prices, swap rule and payment read in one go.'''


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 1000:
        raise ValueError("entry must be at most 1000 characters")
    text.encode("utf-8")  # gate: entry.txt must be valid UTF-8
    return text


def main():
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
