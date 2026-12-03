"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the money-with-wings
emoji -- the wallet's money, already flying away. No words, no letters,
no numbers, nothing but the single emoji.
"""

import os

EMOJI = "\U0001F4B8"  # U+1F4B8 MONEY WITH WINGS

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The entry must be exactly one emoji and nothing else.
    assert len(EMOJI) == 1, "entry must be a single emoji"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
