# The Milo Animation Formula

A reusable, scene-locked prompt formula for AI animation video of
**Milo the Orange Cat and the Rain Lantern** — from the first rainy street
to the lantern's glow. The entry text (`main.py` writes it to
`/output/entry.txt`) is the condensed 961-character version of this formula.

## 1. The prompt template

Every scene prompt is built from the same four blocks, in the same order:

```
[CHARACTER LOCK] + [SCENE ACTION] + [LOOK LOCK] + [SOUND LOCK]
```

Nothing is ever reworded between scenes. If a word changes, the cat drifts.

## 2. Character lock — Milo

Paste this block **verbatim** into every scene prompt:

> Milo, a small orange tabby kitten, round head, big amber eyes, white chest
> patch, striped tail, soft 3D Pixar-style fur, kitten proportions.

Rules that keep him the same cat:

- Same proportions in every shot: kitten-sized, round head, short legs.
- Same markings: white chest patch, striped tail, no extra spots.
- Same fur style: soft 3D Pixar-style, never photoreal, never flat 2D.
- Same eye colour: amber, in every close-up.

## 3. Settings lock

| Setting | Value |
| --- | --- |
| Seed | 7, locked for every scene |
| Frame rate | 24 fps |
| Aspect ratio | 16:9 |
| Scene length | 8 seconds |
| Generation mode | image-to-video from a locked keyframe still |
| Upscale | 4K after animation, before grading |

## 4. Scene-by-scene application

### Scene 1 — The first rainy street

Milo shelters under an awning on a rainy street at night; neon signs
reflect in the puddles. Camera: slow push-in, eye level with the kitten.
Mood: cold, wet, lonely — the lantern has not appeared yet.

### Scene 2 — The lantern appears

A paper lantern glows at the far end of the alley. Milo steps out from
under the awning and follows it, tail up. Camera: low tracking shot
behind Milo, lantern always in frame.

### Scene 3 — Warm light on wet ground

The lantern's light warms the puddles; Milo's eyes widen and catch the
glow. Camera: close-up on Milo's face, shallow depth of field, lantern
soft in the background.

### Scene 4 — The touch

Milo reaches out a paw and touches the lantern; warm glow spreads across
the street, pushing the blue night back. Camera: slow push-in to the paw
and the lantern, hold two seconds on contact.

### Scene 5 — The lantern rises

The rain stops. The lantern rises into the sky and Milo watches it go,
sitting in the drying street. Camera: wide shot, crane up gently with
the lantern, Milo small below.

## 5. Sound lock

The same sound bed runs under every scene — it is what makes five clips
feel like one film:

- **Rain:** steady at −18 dB in every scene, fading only in scene 5.
- **Lantern hum:** a soft 220 Hz sine tone, present whenever the lantern
  is on screen, never louder than the rain.
- **Music:** solo piano, 70 bpm, sparse, same motif in every scene.
- **Voice:** no dialogue, no narration — the story is told by the images.

## 6. Look lock

- **Grade:** teal-orange throughout — cool blue rain against warm lantern
  light. The balance shifts scene by scene (cold in scene 1, warm by
  scene 4) but the palette never changes.
- **Depth of field:** shallow; Milo sharp, background soft.
- **Camera:** slow push-in or gentle tracking only — no cuts inside a
  scene, no whip pans, no handheld shake.
- **Lighting:** one warm practical (the lantern) against cool ambient
  night light; no second warm source appears.

## 7. Workflow

1. **Keyframe still** per scene, from the locked character block.
2. **Animate** image-to-video, seed 7, 8 seconds, 24 fps.
3. **Upscale** to 4K.
4. **Grade** with the teal-orange look lock.
5. **Mix sound** with the sound lock bed.
6. **QC** (see below) before the next scene is started.

## 8. Tool chain

| Step | Tool | Setting |
| --- | --- | --- |
| Keyframe still | image model, same seed | seed 7, 16:9 |
| Animation | image-to-video model | 8 s, 24 fps, seed 7 |
| Upscale | 4K upscaler | 4K, denoise low |
| Grade | colour grading tool | teal-orange LUT, same LUT all scenes |
| Sound | DAW / mixer | rain −18 dB, hum 220 Hz, piano 70 bpm |

Any tool may be swapped for an equivalent — the locks, not the brand,
are what hold the film together.

## 9. QC checklist

Before a scene is accepted:

- [ ] Same cat in every frame — head, eyes, chest patch, tail stripes.
- [ ] No extra limbs, no extra cats, no morphing paws.
- [ ] No flicker between frames; light is steady within a scene.
- [ ] Lantern glow colour matches the previous scene.
- [ ] Rain level and hum level match the sound lock.
- [ ] Camera moves only as the look lock allows.

If any box fails, regenerate that scene from its locked keyframe — never
patch the video by hand, or the drift spreads to the next scene.

## How to run

```sh
python3 main.py
# writes /output/entry.txt (961 characters, UTF-8)
```

The program uses only the Python standard library, reads nothing outside
the repository, and needs no network.
