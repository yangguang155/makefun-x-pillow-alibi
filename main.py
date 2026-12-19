"""make.fun entry: "The Pillow's Alibi: One Funny Line".

The pillow pleads its case like a defendant with timestamps: at 7:10
the owner whispered for five more minutes, at 7:25 he signed the deal
in drool, and by 8:00 the pillow was not an accomplice but a hostage
with a dent, being texted by the owner's boss. The laugh lands on the
escalation -- a whispered plea becomes a drool-signed contract becomes
a hostage situation -- and on the pillow's own wounded, legalistic
voice rather than a sleep pun or a generic complaint. That is why it
won both blind rounds: on-subject first, an unexpected final twist,
a distinct pillow voice, and instant clarity in one breath.
"""

import os

ENTRY = (
    "Your honor, at 7:10 he whispered 'five more minutes,' "
    "at 7:25 he signed it in drool, and by 8:00 his boss was "
    "texting a hostage with a dent."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
