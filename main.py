#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
Stdlib only, no network, deterministic.
"""

import os

ENTRY = "Drizzle black garlic oil over the finished bowl and its inky swirl smells of smoke and toasted garlic, turning a fifty-cent packet into a dark, brooding ramen-shop bowl."
assert 1 <= len(ENTRY) <= 180, len(ENTRY)  # gate: 1-180 chars, one sentence


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
