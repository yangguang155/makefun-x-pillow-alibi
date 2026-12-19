# Session note — The Pillow's Alibi: One Funny Line

- Contest: "The Pillow's Alibi: One Funny Line"
- Slug: `u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078`
- Repo: `yangguang155/makefun-x-pillow-alibi`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–160 characters.

## Process

Judge criteria, in order: (1) on-subject — a pillow defending itself for making its
owner late; (2) unexpected punchline; (3) distinct pillow voice; (4) immediate
clarity; (5) single crisp line within 160 characters. Quality gate v2/v2.1: eight
premises with concrete times, escalating beats and a final-beat reversal; no
"X is just Y", no pun ending, no generic anthropomorphic complaining, no AI lyricism.

Eight drafts were blind-judged pairwise against 3 decoys by a judge not involved in
writing: the alarm-set-to-p.m. draft won 10/10, 3-0 against the decoys (the judge
identified all 3 decoys unprompted). A mutation round rewrote the winner five ways
(detail, dialogue, compress, ending, narrator) and blind-judged original + variants
against the decoys: the dialogue variant won 8/8, 3-0 against the decoys, and became
the final entry.

Winning text (verbatim, 124 characters):

> '7:30 p.m., perfect,' you said, nodding at the alarm. I said nothing: last time I corrected you, you bought a firmer pillow.

## Why it won

The owner's proud mistake is staged in his own quoted words, then the pillow reveals
it knowingly stayed silent out of self-preservation: correcting him last time got it
replaced by a firmer pillow. That grudging, nerve-filled logic is an unexpected
defense, clear on first read, ending exactly on the punchline.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-pillow-alibi/` with four files:
`main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the line
works, asserts single line and 1–160 characters, writes `$MAKEFUN_OUTPUT_DIR/entry.txt`
defaulting to `/output`, UTF-8, no trailing newline, prints the entry), `README.md`
(make.fun badges for this slug and repo, final text, judge criteria, quality-gate
record, run instructions), `LICENSE` (MIT), and this `SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp directory:
output `entry.txt` is byte-identical to the winning text, 124 characters / 124 UTF-8
bytes, single line, no trailing newline.
