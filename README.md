# Friday 27 November 2026 in One Front Page

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/emasinves0-commits/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/emasinves0-commits/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

**Friday 27 November 2026 in one front page** — a broadsheet-style poster
summing up the day's world news in a single 1024×1024 image.

## What it is

- **3 leads** — Iran denies the Kuwait drone strike and blames a
  "false flag"; Hamas weighs its response as overnight strikes kill 9 in
  Gaza; a diesel tanker capsizes off Ibiza with 7,000 tonnes aboard.
- **10 smalls + 26 more** — 39 stories in total across 10 regions, every
  headline verified against reporting first published on 27 November 2026
  (data to 15:00 UTC — a "day so far" edition).
- **A pinned schematic map** — world map plus Europe and Middle East
  insets, all 39 stories located, pins coloured by region.
- **The day in numbers, an hour-by-hour UTC strip, and a DATE CHECK**
  panel that names the big stories that are *not* today (UK migration,
  Ebola, Macy's parade, COP31, Nvidia's AI-server halt, the Uzbek–Kazakh
  border reopening).

## v2 polish (27 Nov 2026)

- Lead icons redrawn (cleaner radar/drone, skyline + moon, ship + slick);
  the black-oval glitch in lead 3 is gone — the slick is now a flat
  dark steel-blue ellipse that reads as oil on water.
- Map and colour hierarchy enriched: blue-grey ocean, warmer land,
  region-coloured pins, darker grey text for legibility.
- Density raised to the news-25 bar: 39 stories / 10 regions / 11 visual
  scenes (v1: 35 / 7). New regions: Africa (Niger attack, S. Africa NHI
  ruling), Southeast Asia (Philippines defence ties), Central Asia (WHO
  health roadmap) — all verified first-published 27 Nov 2026, no
  Indonesia-default theme.

## How it is made

The poster is drawn in code, not by an image model — an image model cannot
render 39 verified headlines legibly at this size. `draw27.py` (Python +
Pillow, Noto Sans Condensed) renders `entry.png` deterministically:
re-running it produces byte-identical output. `main.ts` copies `entry.png`
into `$MAKEFUN_OUTPUT_DIR` and verifies it is under the 1 MiB limit.

```sh
python3 draw27.py   # regenerates entry.png (deterministic)
```

## Files

- `entry.png` — the poster, 1024×1024, ~224 KB
- `draw27.py` — the renderer
- `stories27.py` — the verified story set (39 stories, sources, map pins)
- `main.ts` — entrypoint: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
