# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/muhammadaldy198/news-image-20261203-final/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/muhammadaldy198/news-image-20261203-final/reward.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One 1024×1024 front page holding 64 dated, sourced stories from Thursday
3 December 2026: a masthead with a pin map (stories 1–13), a six-number
strip, a UTC timeline, 3 hero stories with drawn scenes and a
"why it matters" line, 10 more scene cards, and 51 one-line briefs in
three columns — each brief carries its number, headline, source, and a
colour square showing how sure it is (confirmed / official / reported /
claim). A date-check footer lists nearby stories that are *not* from
3 December, so the page never mixes its dates. Scenes are flat drawings,
not photographs.

## Run

```sh
python3 build.py   # redraws entry.png deterministically (Pillow)
python3 main.py    # copies entry.png into $MAKEFUN_OUTPUT_DIR
```

## Files

- `entry.png` — the finished page (1024×1024)
- `build.py` — deterministic Pillow drawing code
- `main.py` — copies `entry.png` to the output directory
- `LICENSE` — MIT
