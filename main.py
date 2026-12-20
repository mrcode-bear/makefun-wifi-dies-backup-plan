"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence, at most 240 characters, giving the plan
for when the Wi-Fi dies completely: treat the router like a
campfire, swap stories about the last things seen online like
sailors remembering land, and blow on it in turns until the
internet feels appreciated enough to return. No links, no account
names, no personal details, no file references.
"""

import os

LINE = (
    "When the Wi-Fi dies, we gather around the router like a campfire, "
    "tell stories of the last things we saw online, and take turns "
    "blowing on it until the internet feels appreciated enough to come back."
)


def main() -> None:
    assert "\n" not in LINE, "the entry must be a single line"
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, cap is 240"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
