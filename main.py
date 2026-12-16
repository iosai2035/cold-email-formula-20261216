#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Writes one copy-paste-ready cold email formula to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
Stdlib only.
"""
import os

ENTRY = """COLD EMAIL FORMULA — copy, fill 5 blanks, send

SUBJECTS (pick 1):
1. [Company]'s [trigger: new team/launch]
2. [pain] still manual, [First name]?
3. How [similar company] cut [pain]
4. 2-min idea for [Company]

OPENER (about them):
Noticed [Company] [trigger: hired/launched/expanded…] — teams then usually feel [pain it creates] first.

EMAIL:
Hi [First name],

Noticed [Company] [trigger] — teams then usually feel [pain] first.

[Similar company] used [product] to [result + number, e.g. cut reply time 38% in 6 weeks], without [usual hassle].

Open to it? Reply "send" and I'll share the 2-min breakdown — no call needed.

— [Your name]

FOLLOW-UP (day 3, same thread):
[First name] — most teams start small, not with a full rollout. Want the 2-min breakdown for [Company], or should I close the loop?

FILL GUIDE (60 sec): trigger/pain = their site/news/post; similar = same size/industry; result = best customer number."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    for section in ("SUBJECTS", "OPENER", "EMAIL", "FOLLOW-UP", "FILL GUIDE"):
        assert section in ENTRY, section
    assert 'Reply "send"' in ENTRY  # one-word, low-friction CTA
    assert "close the loop" in ENTRY  # easy out in the follow-up
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
