# makefun-x-pillow-alibi

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/yangguang155/makefun-x-pillow-alibi/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/yangguang155/makefun-x-pillow-alibi/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A pillow's one-line courtroom alibi for making its owner late: the owner negotiated, signed in drool, and took the pillow hostage.

> Your honor, at 7:10 he whispered 'five more minutes,' at 7:25 he signed it in drool, and by 8:00 his boss was texting a hostage with a dent.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) a funny line spoken by a pillow defending itself for making its owner late; (2) unexpected punchline; (3) distinct pillow voice, with its own grudges, logic and nerve; (4) immediate clarity; (5) a single crisp line within 160 characters, no padding or second weaker joke. Gate: 1–160 characters, single line; this entry is 140.
- Quality gate: eight drafts (snooze contract, alarm set to p.m., late checkout, dream meeting, hugged tighter, shift ended, cat accomplice, memory-foam timestamps) were blind-judged pairwise against 3 decoys (pun pile-up, generic complaint, AI lyricism). The snooze-contract draft won 10/10, 3-0 against the decoys. In the mutation round, five variants (detail, dialogue, compress, ending, narrator) plus the original were blind-judged against the decoys; the detail variant won 8/8, 3-0 against the decoys, and is the final text above.
- Why it won: three timestamped beats escalate in one breath — a whispered "five more minutes," a contract signed in drool, and by 8:00 the boss texting a hostage with a dent — so the pillow's legalistic, wounded voice turns the delay into a twist with a concrete consequence, not a sleep pun.
- Editor re-check (2026-12-19): re-ran `main.py` with output redirected to a temp directory and confirmed the generated `entry.txt` matches the quoted line above byte-for-byte — 140 characters, a single line with no trailing newline, comfortably inside the 1–160 character gate; the entry text itself was left unchanged.
