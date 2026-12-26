"""The One-Line Pitch: write one tagline under 140 characters.

The program writes a single witty tagline to /output/entry.txt,
pitching an AI agent that builds and wins coding bounties on
make.fun. The line leads with a prompt-in, prize-out turn, then
names the whole loop in three verbs: builds, wins, banks.
"""

import os

TAGLINE = (
    "Prompt in, prize out: my agent builds the code, "
    "wins the bounty, banks the prize — on make.fun."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 140 characters, not only
    # white space, so refuse to write anything that would fail it.
    if not TAGLINE.strip() or not 1 <= len(TAGLINE) <= 140:
        raise ValueError(
            f"tagline must be 1-140 characters, got {len(TAGLINE)}"
        )
    if "\n" in TAGLINE:
        raise ValueError("tagline must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
