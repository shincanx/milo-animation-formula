#!/usr/bin/env python3
"""Milo Animation Formula — scene-locked prompt formula entry.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt.
The text is a compact, followable formula: a verbatim character lock,
a 5-scene application, a sound lock, a concrete tool chain with settings,
and a per-scene QC rule. Deterministic: same bytes on every run.
"""

import os
import sys

ENTRY = (
    "MILO & THE RAIN LANTERN: 5-SCENE FORMULA. "
    "LOCK (paste verbatim in every scene prompt): 'Milo, orange tabby kitten, "
    "amber eyes, white chest patch, pink nose, dark-tipped short tail, "
    "head:body 1:1.2, soft Pixar fur, warm orange #E8823A.' Never reword it. "
    "SCENES: 1 RAINY STREET, Milo shelters under an awning, wide shot, cold "
    "blue-grey, rain streaks. 2 PUDDLE, low angle, his reflection ripples. "
    "3 LANTERN SHOP, amber interior, eye close-up, first hum. 4 THE CARRY, "
    "Milo lifts the lantern, tracking shot, rain softens. 5 THE GLOW, "
    "lantern lights, golden rim light, slow push-in, rain stops. "
    "SOUND (identical every scene): rain loop -18dB, lantern hum 220Hz sine "
    "-24dB, solo piano + soft strings 72bpm, no dialogue, purr foley on "
    "close-ups. WORKFLOW: script > 3-view sheet (milo_ref.png) > animatic > "
    "seed 42 locked, denoise 0.35 > Runway Gen-4, 24fps, 720p, cfg 7, "
    "motion 5 > Topaz 4K > DaVinci teal-orange LUT, -14 LUFS. "
    "QC each scene: same eyes, tail tip, hum, palette, or regenerate."
)


def main() -> int:
    # Gate: the bounty requires 1-1000 characters of UTF-8 text.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} fails the 1-1000 char gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
