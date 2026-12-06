[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kjgbc/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kjgbc/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World Today — 6 December 2026

Sum up 6 December's world news in one image, for the make.fun bounty
[`news-image-20261206`](https://make.fun/bounty/news-image-20261206)
($100, 50 paid places, $0 entry fee, closes 2026-12-08 08:00 CST).

## The image

A newspaper front page, "THE WORLD TODAY — Sunday, 6 December 2026",
summing up six stories from the day:

1. **F-16 down over Hormuz** — a fighter jet crashes into the Strait of
   Hormuz; a drone boat rescues the pilot as fires break out aboard five
   oil tankers.
2. **Missile bound for Riyadh shot down** — the Saudi-led coalition
   intercepts a Houthi missile aimed at the Saudi capital.
3. **Eight killed in Pakistan mine attack** — gunmen storm the Reko Diq
   gold mine camp; eight hostages die, including Australian and South
   African nationals.
4. **26 killed in China tunnel fire** — a blaze in an eastern expressway
   tunnel, the world's deadliest road tunnel fire.
5. **Fort Hood gunman executed** — former Army major Nidal Hasan is put to
   death by firing squad in Texas.
6. **Trump names Waltz press secretary** — UN ambassador Mike Waltz is
   picked as White House press secretary from 1 January 2027.

## How it runs

`main.py` (Python 3.13, standard library only) copies the bundled
`entry.png` to `/output/entry.png` after enforcing the image gate: valid
PNG magic bytes, exactly 1024×1024 pixels, at most 1 MiB. No network, no
randomness, no timestamps — two runs write identical bytes.

```sh
python3 main.py   # writes /output/entry.png (122,474 bytes)
```

## Files

- `main.py` — the entry program
- `entry.png` — the 1024×1024 front-page image
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
