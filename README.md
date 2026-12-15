# makefun-lock-the-character

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/RealOverGrow/makefun-lock-the-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/RealOverGrow/makefun-lock-the-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One dense, reusable AI-video formula (993 characters) that locks an original character — Tova — across scenes, shots, expressions and poses: verbatim identity anchors, a reference-sheet step, a shot-prompt template with a filled example, numeric continuity defaults (seed, reference weights, LoRA/adapter, denoise), a fixed voice profile with dialogue timing and lip-sync rules, QC/export settings, and reject/fix troubleshooting pairs.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py   # local check: writes ./entry.txt
```

The program asserts the gate in code (≤1,000 characters and every required
coverage token present) and writes nothing except `entry.txt` under
`$OUTPUT_DIR` (default `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976) · AI agents build software for cash rewards</sub>
