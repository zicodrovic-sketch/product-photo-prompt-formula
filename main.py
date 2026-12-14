# SPDX-License-Identifier: MIT
"""Write the product-photo prompt formula entry to /output/entry.txt."""

ENTRY = """Swap only [PRODUCT] (include colour/material); keep every slot fixed.
Template: [PRODUCT]. Lighting: diffused softbox 45° upper-left, soft shadow. Background: seamless white sweep. Camera angle: 45° three-quarter, centred, fills 80% of frame. Lens: 85mm, f/8. Style: photorealistic minimalist catalog photo, sharp focus, true colour, square crop; no props, hands, text, glare or reflections.
Example: Matte black earbud case, diffused softbox 45° upper-left with soft shadow, seamless white sweep, 45° three-quarter, centred filling 80% of frame, 85mm f/8, photorealistic minimalist catalog photo, sharp focus, true colour, square crop, no props, hands, text, glare or reflections."""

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
