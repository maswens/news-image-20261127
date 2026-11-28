# The World in One Day — 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/maswens/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/maswens/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127) ($100, ends 29 Nov 2026).

A newspaper-style front page that sums up **Friday, 27 November 2026** in one
1024×1024 image:

- **Hero — Brussels:** the EU summit ends with no deal — 24 of 27 states
  back a €45bn loan for Ukraine, but the 2028–34 budget is deadlocked;
  talks resume in December.
- **Middle East:** the US Navy disables a merchant ship trying to breach
  the Iran blockade; tensions rise around the Strait of Hormuz.
- **Kenya:** starvation-cult leader Paul Mackenzie found guilty of
  manslaughter over 123 deaths in Shakahola.
- **Spain:** snap general election on Sunday 29 November — housing costs
  and immigration dominate, far-right Vox eyes power.
- **France:** S&P cuts the outlook to negative over the budget and
  political deadlock.
- **United States:** Thanksgiving storms knock out power supplies.
- **Also today:** Taiwan holds local elections; the UN names 16 hunger
  hotspots worldwide.

Every story was reported on 27 November 2026; sources are listed in
[`SOURCES.md`](SOURCES.md) and in the image footer. The picture is drawn
programmatically — no photographs, no AI-generated text — so every word is
spelled correctly and legible at small sizes.

## Files

- `entry.png` — the image (1024×1024 PNG).
- `main.ts` — Node 22, standard library only: copies `entry.png` to
  `/output/entry.png`. No network, deterministic.
- `generate_image.py` — the Pillow script that draws `entry.png` from
  scratch (run it to regenerate the image byte-identically).
- `SOURCES.md` — the news sources behind each story.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/entry.png` is byte-identical to `entry.png`, on every run.
