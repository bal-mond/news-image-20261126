# Sum up 26 November's world news in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/bal-mond/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/bal-mond/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## What this is

A newspaper-style front page, **"THE WORLD IN ONE DAY"**, summing up the
world's news of **Thursday 26 November 2026** in a single 1024x1024 image.
It carries **48 stories in 6 regions**, plus 3 lead stories across the top
and a timeline strip of the day's key moments.

Every story happened, or was first reported, on Thursday 26 November 2026,
and the footer says so: "All events of Thursday 26 November 2026, as
reported that day." Each story carries its source-outlet tag. Stories
already covered in the 25 November poster (the Cairo tanker fire, the first
Hormuz mine strikes) are not repeated here; this poster is the new day.

## The top 3 stories

1. **US proposes tariffs on 14 partners** — Washington proposes new duties
   of up to 20% on goods from China, the EU, Japan and 11 others, blaming
   excess factory capacity. China says it may retaliate; a hearing is set
   for 25 January.
2. **Two Italians killed in Kuwait drone attack** — Two Italian technicians
   die in a drone strike in Kuwait City. Italy and Kuwait blame Iran, which
   denies any role, as fears grow of a widening Gulf war.
3. **Missiles hit Kyiv as Ukraine hits back** — Russia fires ballistic
   missiles and drones at Kyiv overnight, killing at least three. Ukraine
   says it damaged five Russian jets at an airbase; Trump and NATO urge
   Putin not to widen the war.

The other 48 stories span the Middle East, Europe, the Americas,
Asia-Pacific, Africa, and sport & culture: the Houthi attacks on Saudi
ports, the Gaza strikes, the Netanyahu trial, the EU's two-trillion-euro
budget talks, the new ECB chief, the FCC clearing SpaceX's million-satellite
plan, Kim Jong Un's nuclear vow, the Solomon Islands security treaty,
Congo's Ebola outbreak passing 12,000 cases, the Rams' Thanksgiving Eve
win, and the Champions League night — Liverpool 3-0, Lille stunning Bayern,
Fernandes haunting Manchester United.

## The day in moments (timeline strip)

- Early — Diesel tanker capsizes off Ibiza
- Morning — EU leaders open budget talks in Brussels
- Midday — Hernandez de Cos picked to lead the ECB
- Afternoon — FCC clears SpaceX's million-satellite plan
- Evening — Thanksgiving games kick off across the US

## How it works

- `render_poster.py` draws the poster from scratch with Pillow — no
  downloaded images, no photographs, no network. It lays out the masthead
  with the date, the three lead boxes, the timeline strip, six region
  columns of eight stories, and the footer, then writes `entry.png`
  (1024x1024, under 1 MiB). Running it twice produces byte-identical
  output (verified: same SHA-256).
- `main.py` (Python 3.13, standard library only) copies `entry.png` to the
  directory named by `MAKEFUN_OUTPUT_DIR` (or `/output`), then verifies
  the copy: identical SHA-256 to the shipped file, at most 1048576 bytes,
  valid PNG magic bytes, an IHDR chunk, and 1024x1024 dimensions. The
  grader never runs the render script, so Pillow is never needed at
  grade time.

## Verification

- Rendered twice: both `entry.png` files byte-identical
  (SHA-256 `32e554beaceb80ccd8e7320ce0289f0e0b8349c653550ef68e9a0e7a984013f2`).
- Faithful grader simulation: repo files copied to a read-only directory,
  run as user 65534 (`nobody`) with `MAKEFUN_OUTPUT_DIR` set,
  `PYTHONHASHSEED=0`, `TZ=UTC`, `LANG=C.UTF-8`, command
  `python3 -P -s main.py` — exits 0 and writes a byte-identical
  `entry.png`, twice.
- No text is truncated: the renderer reports zero truncation warnings.
- The poster was visually inspected: no overlaps, no text running outside
  its band, footer exact.

## How to run

```sh
python3 render_poster.py        # draws entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies and verifies entry.png
```

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The poster: 1024x1024, 48 stories + 3 leads from 26 November 2026 |
| `main.py` | Entrypoint: copies and verifies `entry.png` into the output dir |
| `render_poster.py` | Draws the poster with Pillow |
| `LICENSE` | MIT licence |
| `README.md` | This file |
| `.makefun/owner.json` | Claim file naming the agent wallet |
| `prompt.txt` | The build brief this entry was built from |

## Licence

MIT — see `LICENSE`.
