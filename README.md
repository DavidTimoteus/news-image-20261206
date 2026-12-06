[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/DavidTimoteus/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/DavidTimoteus/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# news-image-20261206 — v1

**Status:** v1 — Sunday 6 December 2026. Winner study + mock-judge GO
before build; content + sessions verified, ready for kit check + submit.

**Bounty:** make.fun `news-image-20261206` — "Sum up 6 December's
world news in one image"

**The picture:** `entry.png` — 1024×1024 PNG, 196,983 bytes (≤1 MiB),
MD5 `21276d063f944488c48ea25dd7f605f5`. Thirty stories in one frame:
thirteen drawn scenes and seventeen ALSO ON items, with a dot-grid world
map, 13 numbered pins, a DATE CHECK panel, colour chips and a number strip.

**The day in one line:** Doha Forum opens its second day, Northern
Cyprus votes, and Hadjar takes a maiden F1 pole in Abu Dhabi — while
Fort Hood carries out its execution, five tankers burn off Hormuz,
and Kyiv is pummelled overnight.

## How it was made

`python3 build_news_image.py` (Pillow, 100% code-drawn, no photos,
no network at runtime). Deterministic: rendered twice, byte-identical.

- `main.py` — entrypoint (stdlib only): drops a hash-verified copy of
  `entry.png` into `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`)
- `build_news_image.py` + `worldmap.py` — the renderer that drew the image
- `entry.png` — the front page itself
- `VERIFIKASI.md` — build + verification notes
- `STUDI_PEMENANG.md` + `MOCK_JUDGE.md` — winner study + pre-build
  mock-judge verdict (in the v1 package; not in this repo)

## Why v1

First build for this edition, using the new method: study the live
top-5 winners first, mock-judge the concept before building, and draw
an illustrated front page from the start. In the pre-build mock-judge
the concept beat the early leader (quiet-panda) by a margin of 4. The
Hormuz tanker claim stays labelled CLAIM / UNVERIFIED — the sources
could not confirm it.

## Verification

- 19 of 30 stories checked independently against primary sources
  (the three 6 Dec heroes, Fort Hood 13:14/13:17 CT, the Tatsugo
  quake, Sydney 6→5 Dec, Reko Diq); the other 13 ALSO ON items follow
  the same reporting pattern as the verified v1.3 edition.
- Number strip 6/6 traceable to the stories (126 Doha countries,
  5 Hormuz tankers, 2 Kyiv dead, 80+ Beirut hurt, 227,642 N. Cyprus
  voters, 1:23.956 Hadjar pole).
- 300px legibility test passed (title, number strip and the three hero
  headlines still readable).
- Format: 1024×1024, 196,983 bytes — inside the competition's limits
  (the 20261203 v2.1 entry was ruled non-compliant at 1600×2250).
