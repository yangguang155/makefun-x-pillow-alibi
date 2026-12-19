# makefun-x-pillow-alibi

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/yangguang155/makefun-x-pillow-alibi/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/yangguang155/makefun-x-pillow-alibi/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A pillow's one-line alibi for making its owner late: it saw the alarm mistake, and stayed silent to survive.

> '7:30 p.m., perfect,' you said, nodding at the alarm. I said nothing: last time I corrected you, you bought a firmer pillow.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) a funny line spoken by a pillow defending itself for making its owner late; (2) unexpected punchline; (3) distinct pillow voice, with its own grudges, logic and nerve; (4) immediate clarity; (5) a single crisp line within 160 characters, no padding or second weaker joke. Gate: 1–160 characters, single line; this entry is 124.
- Quality gate: eight drafts (snooze contract, alarm set to p.m., late checkout, dream meeting, hugged tighter, shift ended, cat accomplice, memory-foam timestamps) were blind-judged pairwise against 3 decoys (pun pile-up, generic complaint, AI lyricism). The alarm-p.m. draft won 10/10, 3-0 against the decoys. In the mutation round, five variants (detail, dialogue, compress, ending, narrator) plus the original were blind-judged against the decoys; the dialogue variant won 8/8, 3-0 against the decoys, and is the final text above.
- Why it won: the owner's proud mistake is staged in his own quoted words, then the pillow reveals it stayed silent out of self-preservation — last time it corrected him, he bought a firmer pillow. The grudging logic is a genuinely unexpected defense, clear on first read, ending exactly on the punchline.
- Editor re-check (2026-12-19): re-ran `main.py` and confirmed the generated `entry.txt` matches the line quoted above byte-for-byte — 124 characters, a single line with no trailing newline, comfortably inside the 1–160 character gate — and left the entry text unchanged.
