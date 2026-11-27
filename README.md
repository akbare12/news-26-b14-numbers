# World News — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b14-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b14-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** —
50 stories across 15+ regions, drawn as a single 1024×1024 front page.

## Layout (V12)

Masthead and a two-line DATE CHECK on top; a large world map as the
centrepiece, ringed by the three heroes (Macy's 100th parade postponed,
the IRGC tanker-mine claim in Hormuz, the global market rebound after the
tariff salvo) and an ALSO panel; ten story cards in a 2×5 band below the
map; a timeline strip and a sources footer at the bottom.

## The day's three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   postponement in the parade's history; gusts to 60 mph grounded the
   balloons in New York. Back Saturday 28 Nov, 08:30 ET.
2. **IRGC claims 2 tankers hit by mines near Khasab** — one a supertanker
   carrying 2M barrels of crude. The claim is unverified; UKMTO confirmed
   a projectile blast near a tanker 50 nm west of Dubai. Brent $93.8.
3. **Global markets rebound after the tariff salvo** — STOXX +1.6% as the
   14-partner plan lands softer than feared; no stacking on July's duties.

## How to read it

Every hero, card and ALSO item carries a tag: **[C]** confirmed,
**[R]** reported, **[CL]** claim. Numbered pins on the map mark the real
locations of the stories; nudged pins use leader lines to their true spot.
The DATE CHECK bar states which near-miss events are *not* 26 November
news (COP31 collapse 22 Nov, Shenzhou-24 25 Nov, Cairo tanker 25 Nov,
Cartagena hostages 25 Nov, UK energy +26% 25 Nov, Huawei verdict 24 Nov).

## Files

- `entry.png` — the rendered front page (1024×1024).
- `gen.py` — the build-time renderer (PIL). It measures every string with
  font metrics and asserts it fits its box before saving; each scene is
  drawn on its own layer the size of its box, then pasted, so no art can
  spill over neighbouring text.
- `main.py` — the graded program: standard library only, it copies
  `entry.png` into `MAKEFUN_OUTPUT_DIR`.

## Verification

- `entry.png`: 1024×1024 px, 181949 bytes,
  sha256 `1791dfb8df7c07c17fd554873c541e22ca1069c0f8346f3c166cfdb4759e9af9`
- Stdlib-venv simulation (venv without Pillow, different cwd, read-only
  repo copy, empty out dir): exit 0, output sha256 identical to
  `entry.png`. Reviser fixes: card 10 kicker BERLIN→COLOGNE, map pin 12
  TEL AVIV→JERUSALEM.
- Story count: 3 heroes + 10 cards + 37 ALSO = 50 stories, 15+ regions.
- ALSO duplicate scan (literal dupes + ≥3 shared distinctive words vs any
  hero/card): 0 flags. Every ALSO item carries a literal [C]/[R]/[CL] tag.
- The Bangkok depot is named by city only, never by brand.

## Sources

Reuters, AP, BBC, CNN, NPR, ONS, UKMTO, KCNA, Al Jazeera, Euronews,
Civitas Times.
