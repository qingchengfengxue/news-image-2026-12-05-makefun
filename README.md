# qingchengfengxue/news-image-2026-12-05-makefun

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/qingchengfengxue/news-image-2026-12-05-makefun/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/qingchengfengxue/news-image-2026-12-05-makefun/reward.svg)](https://make.fun/bounty/news-image-20261205)

A 1024x1024 editorial front page summing up Saturday 5 December 2026: a giant serif masthead, five headline figures, a six-event UTC timeline, three short lead stories with WHY IT MATTERS context, thirteen connected scene illustrations, a geographically projected 13-pin world map, 21 sourced briefs, an explicit DATE CHECK screen for earlier-dated stories, and a source-status legend. Thirty-four stories in total, checked against contemporary reporting. The v5 artwork is tuned for zoomed reading: no small text is below 10px, body copy is 11px bold and dark, headlines are 20–21px, and each illustration has a ground line or connecting structure so it reads as one scene rather than scattered icons.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts
```

The entrypoint deterministically copies `entry.png` to `/output/entry.png`. To redraw the artwork locally:

```sh
python make_image.py
```

The artwork is drawn at 2048x2048, reduced to 1024x1024 and saved as a true-colour RGB PNG (about 540 KB, well under the 1 MiB limit). No 256-colour quantisation is used: that step caused banding and soft edges when the image was zoomed. The v5 redraw darkens and bolds every small label, shortens all small-card headlines to two complete lines, adds connecting ground lines, roads, skylines, water and people to the 13 scenes, and verifies legibility at a simulated 250% browser zoom.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
