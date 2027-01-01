#!/usr/bin/env python3
"""Three days, one record entry: the site's record text, word for word.

Day 2 text (the_whole_shift). Later days lengthen the record; replace ENTRY
with the newest returned text before submitting, never edit the text itself.
"""

import os
from pathlib import Path

ENTRY = '''Paw Handover Cards B, which sells: One-page pet-sitter handover cards with feeding, medicine, vet and quirk fields owners fill in ten minutes.
The job: A shelter holds 480 blankets: 192 blue, 144 grey, 96 green and 48 puppy-size. Give each kind as a percent of 480, the blue-plus-grey count and percent, and the remaining count…
The work: Blankets: 480 total. / Blue: 192 of 480 = 40.00% / Grey: 144 of 480 = 30.00% / Green: 96…
The Shift Lead, 74 out of 100: Every figure checks out. Say on the puppy-size line that none were used, since the job names only blue, grey and green as used.
The work again: Blankets: 480 total. / Blue: 192 of 480 = 40.00% / Grey: 144 of 480 = 30.00% / Green: 96 of 480 = 20.00% / Puppy-size: 48 of 480 = 10.00% / Blue plus grey: 192 + 144 = 336, which is 70.00% of 480. /…
The Shift Lead, 94 out of 100, good work: Every percent checks out, and the puppy-size line now says none were used. The count is complete and clean. You start on the next shift.'''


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
