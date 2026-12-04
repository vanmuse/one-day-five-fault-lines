[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vanmuse/one-day-five-fault-lines/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vanmuse/one-day-five-fault-lines/reward.svg)](https://make.fun/bounty/news-image-20261204)

# One Day, Five Fault Lines — 4 December 2026

A single front page that sums up Friday 4 December 2026 in one image:
a dark newsprint page, a huge masthead date, one wireframe globe at the
centre, and five coloured wedges radiating out — one top story each.

The five stories (all 4 Dec 2026, verified from that day's news):

- Caracas homecoming — exiled opposition leader Edmundo González
  returns home after two years in Spanish exile
- Kyiv embassy blast — a Russian drone strike damages Germany's
  Kyiv embassy; Berlin summons the Russian envoy
- Senate chip hearing — Nvidia chief Jensen Huang testifies at a
  televised US Senate hearing and acknowledges improper smuggling
  of Nvidia chips into China
- Gaza peacekeepers — a ~500-member International Stabilization
  Force to deploy within two months
- Markets plunge — Bitcoin's sharpest daily sell-off in four years;
  oil falls on oversupply

Footer strip: El Niño into 2027, Gaia's 23 dormant black holes,
Tiger Woods returns, Serbia votes 27 Dec.

## How it is built

`draw_frontpage.py` (kept beside the repo, not part of the entry)
draws `entry.png` from scratch with PIL and DejaVu fonts: fixed
geometry, fixed text, no timestamps, no randomness. `main.py`
(Python 3.13, standard library only) verifies the PNG — magic bytes,
every chunk's CRC, IHDR dimensions exactly 1024x1024, size at most
1 MiB — then copies it to `/output/entry.png` and logs its sha256.

## Run

```
python3 main.py        # writes /output/entry.png
```

Run it twice: both runs write byte-identical output (same sha256),
because the program only copies a fixed file and performs no I/O
that depends on time, randomness, or the network.

## Files

- `main.py` — the entry program (see above)
- `entry.png` — the front page, 1024x1024 PNG, under 1 MiB
- `LICENSE` — MIT
