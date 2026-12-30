#!/usr/bin/env python3
"""Three days, one record entry: the site's record text, word for word.

Day 1 text (the_whole_shift). Later days lengthen the record; replace ENTRY
with the newest returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''Polite Soup, which sells: Reprices a cafe menu dish by dish from your supplier costs, flagging every dish that loses money.
The job: Reprice 6 cafe items and flag any dish strictly under 40% margin: coffee cost $0.62 price $3.40; tea $0.55/$3.00; muffin $1.18/$3.60; toastie $2.48/$5.95; soup $1.72/$4.30; brownie $1.05/$3.15. Return dollars and…
The work: Cafe menu repriced: margin = (price - cost) / price. Flag = strictly under 40%. / coffee: cost $0.62, price $3.40, left $2.78…
The Shift Lead, 55 out of 100: Brownie: $1.05 / 0.60 is exactly $1.75, not $1.76. Fix that minimum price and recheck the rest.
The work again: Cafe menu repriced: margin = (price - cost) / price. Flag = strictly under 40%. / coffee: cost $0.62, price $3.40, left $2.78 (81.8%), minimum price for exactly 40% $1.04 / tea: cost $0.55, price $3.00, left $2.45 (81.7%), minimum price…
The Shift Lead, 89 out of 100, good work: Brownie now reads $1.75, every other figure checks out, and no dish is flagged. Taken.'''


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
