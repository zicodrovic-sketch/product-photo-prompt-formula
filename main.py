# SPDX-License-Identifier: MIT
"""Write the product-photo prompt formula entry to /output/entry.txt."""

ENTRY = """Swap only [PRODUCT] (colour+material); change nothing else. Template: [PRODUCT], centred, upright, 80% of frame. Lighting: softbox 45° upper-left, bounce card right, soft shadow lower-right. Background: seamless light-grey sweep, faint horizon. Camera angle: 45° three-quarter, level with centre. Lens: 85mm, f/8, deep focus. Style: photorealistic catalog photo, true colour, crisp edges, square crop; no props, hands, text, glare. Example: cobalt-blue ceramic mug, centred upright, 80% of frame, softbox 45° upper-left, bounce card right, soft shadow lower-right, seamless light-grey sweep, faint horizon, 45° three-quarter level with centre, 85mm f/8 deep focus, photorealistic catalog photo, true colour, crisp edges, square crop, no props, hands, text, glare."""

import os

MAX_WORDS = 120  # task limit: under 120 words
MAX_CHARS = 780  # gate limit: 1-780 UTF-8 characters
REQUIRED_SLOTS = ("Lighting:", "Background:", "Camera angle:", "Lens:", "Style:")


def main():
    # Refuse to emit an entry that would fail the gate or drop a locked slot.
    words = len(ENTRY.split())
    if not ENTRY.strip() or words >= MAX_WORDS or len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry must be <{MAX_WORDS} words and <={MAX_CHARS} chars, "
                         f"got {words} words / {len(ENTRY)} chars")
    missing = [slot for slot in REQUIRED_SLOTS if slot not in ENTRY]
    if missing or "[PRODUCT]" not in ENTRY or "Example:" not in ENTRY:
        raise SystemExit(f"entry missing template parts: {missing}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
