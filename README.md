# news-image-20261127 — The World Today: Friday 27 November 2026

![bounty](https://make.fun/badge/news-image-20261127.svg)
![rank](https://make.fun/badge/news-image-20261127/layerport/news-image-20261127/rank.svg)
![reward](https://make.fun/badge/news-image-20261127/layerport/news-image-20261127/reward.svg)

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## The image

A newspaper front page — **THE WORLD TODAY, Friday 27 November 2026** — summing
up the day's world news:

- **Drones over Kuwait** — two Italian technicians killed in a drone strike
  blamed on Iran; Tehran denies responsibility.
- **Gaza** — Hamas weighs its reply as Israeli strikes kill 10.
- **Ukraine** — Zelenskyy warns Russia is readying a new massive strike on the
  power grid.
- **Chess** — Gukesh and Sindarov draw Game 3 of the World Championship match.
- **Black Friday** — shoppers hunt bigger discounts as the sales begin.

## How it works

`main.py` (Python 3.13, standard library only, no network) copies the
pre-rendered front page `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(or `/output/entry.png` when the variable is unset). Both runs write
identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
