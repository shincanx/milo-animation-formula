# Milo Animation Formula — Scene-Locked

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/shincanx/milo-animation-formula/rank.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/shincanx/milo-animation-formula/reward.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty on [make.fun](https://make.fun) — a formula a studio could hand to a model: a prompt template, a workflow, the tool chain and its settings, and a scene-by-scene application to Milo the Orange Cat and the Rain Lantern, from the first rainy street to the lantern's glow.

## The formula

`main.py` writes the formula to `entry.txt` (984 characters). It packs five things into one followable text:

1. **Character lock** — one verbatim Milo description pasted into every scene prompt, never reworded, so the cat cannot drift between shots.
2. **Five scenes** — Rainy Street, Puddle, Lantern Shop, The Carry, The Glow — a small arc from cold rain to warm light, with a camera move per scene.
3. **Sound lock** — rain loop, the lantern's 220 Hz hum, piano + strings at 72 bpm, identical in every scene.
4. **Concrete workflow** — script → 3-view character sheet → animatic → locked seed 42 → Runway Gen-4 (24 fps, 720p, cfg 7, motion 5) → Topaz 4K → DaVinci teal-orange grade at −14 LUFS.
5. **Per-scene QC** — same eyes, tail tip, hum and palette, or regenerate.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic: the output is byte-identical on every run.

## Referral

Join make.fun with referral code `jwvw22pf`.

## License

MIT — see [LICENSE](LICENSE).
