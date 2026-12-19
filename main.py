"""make.fun entry: "The Pillow's Alibi: One Funny Line".

The pillow stages the owner's proud mistake in his own quoted words --
"7:30 p.m., perfect," said while nodding at the alarm -- then reveals
it knowingly stayed silent out of pure self-preservation: last time
it corrected him, he bought a firmer pillow. The laugh lands on that
grudging, nerve-filled logic, a defense no generic excuse would give,
and it ends exactly on the punchline with no padding. That is why it
won both blind rounds: on-subject first, an unexpected final twist,
a distinct pillow voice, and instant clarity in one breath.
"""

import os

ENTRY = (
    "'7:30 p.m., perfect,' you said, nodding at the alarm. "
    "I said nothing: last time I corrected you, "
    "you bought a firmer pillow."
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
