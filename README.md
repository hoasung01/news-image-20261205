# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/hoasung01/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/hoasung01/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty
**"Sum up 5 December's world news in one image"**
(`news-image-20261205`, $100 USDC, 50 places paid).

Repository owner: **hoasung01** — https://github.com/hoasung01

## The image

A single 1024x1024 PNG editorial front page, "THE WORLD IN ONE DAY —
SATURDAY 5 DECEMBER 2026", with five illustrated panels, each with a
short, legible headline:

1. **TUNNEL FIRE KILLS 26 — CHINA**
   A truck tyre fire traps a bus in Fujian's Jikeng tunnel; 22 die at
   the scene, 4 more in hospital.
2. **MINE HOSTAGES SEIZED — PAKISTAN**
   Militants storm Barrick's Reko Diq copper-gold mine in Balochistan;
   5 killed, about 30 hostages, including 2 Australians; 950 rescued.
3. **THREE TANKERS ATTACKED — GULF / UAE**
   Unknown projectiles hit 3 tankers off Fujairah in 2 days; 3 crew
   hurt, all 33 aboard the Indian tanker MT Desh Viraat safe.
4. **F-16 DOWN, PILOT SAVED — HORMUZ**
   A US jet crashes near the Strait of Hormuz; a drone boat rescues
   the pilot off Oman.
5. **JOBS SHOCK: 6,000 CUT — USA**
   US employers cut 6,000 jobs in November, far below the 90,000
   expected; the jobless rate fell to 4.0%.

The image is `entry.png` (1024x1024, 98,602 bytes, under the 1 MiB
limit). No facts were invented; see `NOTES.md` for the verified
sources.

## How it works

`main.py` (Python 3.13, standard library only, no network) copies
`entry.png` to `/output/entry.png`. Before copying it checks that the
source file exists and starts with the PNG signature, and after
copying it checks the output matches the source bytes. It writes no
timestamps or random data, so two runs produce byte-identical output.

```sh
python3 main.py
# Wrote /output/entry.png (98602 bytes, sha256 …)
```

## Status

This repository is the complete entry, in the public GitHub
repository `hoasung01/news-image-20261205` under the MIT licence
(`LICENSE`), for the bounty above. The deadline is
**Mon 7 Dec 2026, 00:00 UTC / 07:00 Vietnam time**.

## Licence

MIT — see `LICENSE`.
