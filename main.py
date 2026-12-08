#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Toss the drained noodles through a smoking-hot oiled wok until the "
    "edges char and crackle, then flood the bowl with broth \u2014 smoke, "
    "crunch and silk in a single spoonful."
)
# 168 characters, one sentence, one upgrade: wok-charring the drained
# noodles (wok hei) before the broth goes in. Real, kitchen-plausible,
# vivid (smoke, char, crackle, crunch, silk), and past the obvious
# egg / cheese / chili-oil additions.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
