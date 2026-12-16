#!/usr/bin/env python3
"""Verify the entry text: length, sections, placeholders, subjects."""
import re
import main


def check():
    text = main.ENTRY
    print("chars:", len(text))
    assert 1 <= len(text) <= 1000
    assert text.strip()
    for section in ("SUBJECTS", "OPENER", "EMAIL", "FOLLOW-UP", "FILL GUIDE"):
        assert section in text, section
        print("section ok:", section)
    placeholders = re.findall(r"\[[^\]]+\]", text)
    print("placeholders:", len(placeholders), placeholders)
    assert len(placeholders) >= 8
    subjects = re.findall(r"^\d\.\s+(.+)$", text, re.M)
    print("subjects:", subjects)
    assert len(subjects) == 4
    assert len(set(subjects)) == 4, "subjects must be distinct"
    for s in subjects:
        assert len(s) <= 45, s
        print(f"subject ({len(s)} chars): {s}")
    # Exactly one low-friction CTA, answerable in one word.
    assert text.count('Reply "send"') == 1
    # Follow-up reuses only [First name] / [Company] — no leftover mess.
    follow_up = text.split("FOLLOW-UP")[1].split("FILL GUIDE")[0]
    fu_placeholders = re.findall(r"\[[^\]]+\]", follow_up)
    print("follow-up placeholders:", fu_placeholders)
    assert set(fu_placeholders) <= {"[First name]", "[Company]"}
    assert "close the loop" in follow_up
    # Dense but not padded: target band for this entry.
    assert 850 <= len(text) <= 960, len(text)
    print("all checks passed")


if __name__ == "__main__":
    check()
