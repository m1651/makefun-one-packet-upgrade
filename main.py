"""One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt: the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

ENTRY = (
    "Press the drained noodles into a smoking-hot oiled pan until a nutty "
    "golden crust crackles, then flood it with the broth so the edges stay "
    "crisp while the centre drinks it in."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
