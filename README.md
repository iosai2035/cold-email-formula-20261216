# Cold Email Formula Any Sales Team Can Send

[![make.fun](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/iosai2035/cold-email-formula-20261216/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/iosai2035/cold-email-formula-20261216/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

A reusable cold email formula any sales team can copy, fill in under a minute, and send for any product: four distinct subject lines (trigger, pain question, peer proof, direct offer), a one-sentence personalized opener built on a real trigger, a short email with one proof slot and a single one-word CTA (`Reply "send"`), and a day-3 in-thread follow-up with a new angle and an easy out. A one-line fill guide says where to find every blank.

## Run

From this directory (no dependencies to install — Python 3 standard library only):

```bash
python3 main.py        # generate the formula
python3 test_entry.py  # verify the generated entry
```

`main.py` writes the formula to `/output/entry.txt`, falling back to `./entry.txt` if `/output` is not writable. Run `test_entry.py` after generating: it verifies the 1–1000 character gate, required sections, placeholders, and subject lengths.
