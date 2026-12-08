"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python standard library only; no network, no files outside the repo.

The formula itself is one prompt template reused scene by scene: a
character lock that pastes the same Milo into every scene prompt, a
settings lock (seed 7, 24fps, 16:9, 8s a scene), a five-scene arc from
the first rainy street to the lantern rising, a sound lock (rain -18dB,
lantern hum 220Hz, solo piano 70bpm) and a teal-orange look lock.
"""

import os
import sys

FORMULA = (
    "MILO FORMULA \u2014 one prompt template, reused scene by scene. "
    "CHARACTER LOCK (paste verbatim every scene): 'Milo, a small orange tabby "
    "kitten, round head, big amber eyes, white chest patch, striped tail, "
    "soft 3D Pixar-style fur, kitten proportions.' SETTINGS LOCK: seed 7, "
    "24fps, 16:9, 8s per scene, image-to-video, locked keyframe. WORKFLOW: "
    "1) still keyframe per scene 2) animate 3) upscale 4K 4) grade 5) mix "
    "sound. SCENES: 1) Rainy street: Milo shelters under an awning; neon in "
    "puddles. 2) A paper lantern glows in the alley; Milo follows it. "
    "3) Lantern light warms puddles; Milo's eyes widen. 4) Milo touches the "
    "lantern; warm glow spreads. 5) Rain stops, lantern rises into the sky, "
    "Milo watches. SOUND LOCK: rain at -18dB in every scene, lantern hum "
    "220Hz sine, solo piano 70bpm, no dialogue. LOOK LOCK: teal-orange "
    "grade, warm lantern vs cool rain, shallow depth of field, slow push-in "
    "only. QC: same cat every frame, no extra limbs, no flicker, no drift."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = FORMULA
    # Gate: 1-1000 UTF-8 characters, not only whitespace. The judge never
    # sees an entry that fails this, so refuse loudly instead of writing
    # a bad file.
    if not (1 <= len(text) <= 1000) or not text.strip():
        print(f"entry out of gate: {len(text)} chars", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "round-trip mismatch"
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
