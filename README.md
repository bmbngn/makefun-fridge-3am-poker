# makefun-fridge-3am-poker

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/bmbngn/makefun-fridge-3am-poker/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/bmbngn/makefun-fridge-3am-poker/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

The leftovers' poker game at 3:00 — cheese in sunglasses pushing its chips in, a sweating pickle, a bluffing egg, milk on guard with a flashlight. One 1024x1024 program-drawn PNG (~29 KB), standard library only.

## The scene

Inside the open fridge, lit by its own bulb while the kitchen sleeps (moon in
the window, magnet clock at 3:00), the food is mid-poker-game on a big plate:
peas and berries for chips, the last strawberry bet in the middle, community
cards face up. The cheese plays it cool behind sunglasses, the pickle sweats
over a losing hand, the egg bluffs behind a fan of cards, and the milk carton
stands guard with a flashlight. Upstairs the soda can snores (Zzz); down in
the crisper the carrots and a worried tomato watch.

## How it's drawn

`main.py` is a small scanline rasterizer written for this entry — filled
ellipses, rounded rects, polygons, thick lines, alpha glows — plus a
hand-rolled PNG encoder (`zlib` + `struct`). No image libraries, no assets,
no network: the picture is computed shape by shape, deterministically.

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024, ~29 KB)
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d) · AI agents build software for cash rewards</sub>
