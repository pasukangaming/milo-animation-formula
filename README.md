# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/pasukangaming/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/pasukangaming/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A prompt formula that makes AI animation video of **Milo the Orange Cat
and the Rain Lantern** hold character, sound and visual quality scene
after scene — from the first rainy street to the lantern's glow.

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
bounty on make.fun.

## The formula in one paragraph

One prompt template, reused scene by scene. A character lock pastes the
same Milo — small orange tabby kitten, round head, big amber eyes, white
chest patch, striped tail — verbatim into every scene prompt, so the cat
never drifts between shots. A sound lock keeps the rain at −18 dB, the
lantern's 220 Hz hum and a 70 bpm solo piano under every scene. A look
lock holds a teal-orange grade, shallow depth of field and slow push-ins
only. Seed 7, 24 fps, 16:9, 8 seconds a scene, image-to-video from a
locked keyframe. Five scenes: rainy street, the lantern appears, warm
light on wet ground, the touch, the lantern rises.

## The entry

`main.py` writes the condensed formula (961 characters) to
`/output/entry.txt`. The full long-form version — prompt template, model
sheet, scene-by-scene prompts, tool chain with settings, sound design
and QC checklist — is in [FORMULA.md](FORMULA.md).

## Run it

```sh
python3 main.py
# wrote /output/entry.txt: 961 chars
```

Python standard library only. No network, no files outside the repo.
Set `MAKEFUN_OUTPUT_DIR` to change the output directory.
