#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (gate: UTF-8, 1-1000 chars).
Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "MILO FORMULA - paste LOCK in every shot; change only SCENE.\n"
    "LOCK: Milo, orange tabby kitten, green eyes, cream belly, red scarf, big head, "
    "1:2 body, soft 3D fur, seed 42, same model every shot.\n"
    "TEMPLATE: [LOCK] + [SCENE] + CAMERA 35mm dolly-in eye-level + LIGHT blue rain vs "
    "amber lantern + SOUND rain -18dB, lantern hum 220Hz, soft piano.\n"
    "S1 Rainy street: Milo shelters under awning, neon in puddles, rain streaks.\n"
    "S2 Alley: Milo chases a glowing moth to the lantern shop, wet cobbles shine.\n"
    "S3 Lantern shop: old keeper hands Milo the Rain Lantern, dust in amber beam.\n"
    "S4 Lantern lit: Milo lifts the lantern, rain bends around its glow, hum swells.\n"
    "S5 Finale: whole street warms, Milo smiles, lantern light on wet fur.\n"
    "WORKFLOW: 1 lock seed+LOCK 2 board 5 shots 3 generate 24fps 16:9 denoise 0.35 "
    "CFG 7 4 upscale, teal-orange grade, grain 5% 5 mix rain+hum+piano to -14 LUFS "
    "6 QC: same cat every frame or re-roll seed 42.\n"
    "RUN IT: no step needs a question; drifted shot? re-roll, LOCK unchanged."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
