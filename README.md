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

`main.py` is Python 3.13 with Pillow only. It draws every shape itself —
rounded rectangles, ellipses, arcs, a parametric heart and wavy steam
ribbons — at 2× resolution and downscales to 1024×1024 for smooth edges,
so the output is a clean flat-colour game icon.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

No network, no timestamps, no randomness: two runs produce a
byte-identical `entry.png`.
