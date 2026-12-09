# Scene-Locked: The Milo Animation Formula

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![make.fun kit](https://img.shields.io/badge/make.fun-kit-green)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/kit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A formula a studio could hand to a model: a prompt template, a workflow, the tool
chain and its settings, and a scene-by-scene application to **Milo the Orange Cat
and the Rain Lantern** — from the first rainy street to the lantern's glow.

## What it does

`main.py` writes the formula to `/output/entry.txt` (995 characters, inside the
1–1000 gate). The formula:

- **LOCK** — Milo's design pinned once (orange tabby, green eyes, cream belly,
  red scarf, 1:2 body, seed 42) and pasted into every shot, so the cat never drifts.
- **TEMPLATE** — `[LOCK] + [SCENE] + CAMERA + LIGHT + SOUND`, one line per scene.
- **Scenes S1–S5** — rainy street, alley, lantern shop, lantern lit, glow finale.
- **Sound lock** — rain at −18 dB, lantern hum at 220 Hz, soft piano, carried
  scene to scene.
- **Workflow** — lock seed, board 5 shots, generate 24 fps 16:9 (denoise 0.35,
  CFG 7), upscale, teal-orange grade, 5% grain, mix to −14 LUFS, QC every frame.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic: every run writes byte-identical output.

## Competition

- Bounty: [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
- Prize pool: $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45)
- Entry: `main.py` → `/output/entry.txt`
