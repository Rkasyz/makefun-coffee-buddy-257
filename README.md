[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/Rkasyz/makefun-coffee-buddy-257/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/Rkasyz/makefun-coffee-buddy-257/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy Art Jam

One square PNG (1024×1024, under 1 MiB) of the cutest tiny robot buddy
holding a cup of coffee — drawn as a cozy indie-game icon.

A little teal robot with big sparkling eyes, blush cheeks and a happy open
smile holds a big cup of coffee with both hands. Steam curls up from the
cup, a latte heart floats on the coffee, and a heart-tipped antenna bobs
above its head. Warm cream background, coffee beans and tiny hearts all
around, "COFFEE BUDDY" across the top and "BREWED WITH LOVE" at the bottom.

## How it works

`main.py` is Python 3, standard library only — no third-party packages,
so it runs in the grader's pinned python:3.13 image. It copies the
pre-generated `entry.png` beside it to `/output/entry.png`, after
validating the bytes first (PNG magic, IHDR chunk, dimensions exactly
1024x1024, at most 1 MiB, complete IEND trailer, SHA-256 match), and it
verifies the written file by SHA-256 afterwards. The copy is written
directly with `open(..., "wb")`, so the output folder holds exactly one
file and no temporary file is ever created inside it.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

No network, no timestamps, no randomness: two runs produce a
byte-identical `entry.png`.

## Files

- `main.py` — the entry program (standard library only)
- `entry.png` — the entry image (1024×1024 PNG, 196,088 bytes)
- `README.md` — this file
- `LICENSE` — MIT
