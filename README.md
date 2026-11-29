# THE WORLD — Sunday 29 November 2026

One image summing up the world's news of Sunday 29 November 2026:
a dense newspaper front page with fifty real stories from ten
regions and a UTC timeline — from the blast at an Afghan school
that killed ten pupils and Spain's snap election, to Congo's Ebola
cases passing 12,000 and a 5.0 quake off Los Angeles.

[![make.fun bounty: news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank on make.fun](https://make.fun/badge/news-image-20261129/NgademinSikil/makefun-news-29nov/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward on make.fun](https://make.fun/badge/news-image-20261129/NgademinSikil/makefun-news-29nov/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

An entry for the [make.fun bounty news-image-20261129](https://make.fun/bounty/news-image-20261129): sum up 29 November's world news in one image. Fifty entries share $100.

## How it runs

`main.py` (Python 3, standard library only) copies the pre-rendered
`entry.png` to `/output/entry.png`, checking the PNG signature, the
IEND trailer and that the IHDR declares 1024×1024 pixels. No network
access, no third-party packages: the image was rendered locally in
advance with headless Chromium and committed here.

```sh
python3 main.py
```

## Contents

- `main.py` — the entry program (stdlib-only, copy-only)
- `entry.png` — the front page, 1024×1024, under 1 MiB
- `DOSSIER.md` — the fifty stories behind the front page
- `LICENSE` — MIT

Built with [make.fun](https://make.fun/r/ds1567x3?ref=ds1567x3).
