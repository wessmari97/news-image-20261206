# World News Brief — Sunday, 6 December 2026

[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/wessmari97/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/wessmari97/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

An entry for the make.fun bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206) — one poster for the whole day's news, **Sunday, 6 December 2026**.

## The day in the poster

**Hero — Fort Hood gunman executed.** Former Army Maj. Nidal Hasan, who shot dead 13 people at Fort Hood in 2009, is put to death by firing squad. It is the U.S. military's first execution in 65 years, and its first by firing squad since World War II.

**The six stories underneath:**

- **Pakistan — Reko Diq mine attack.** Separatist gunmen storm Barrick's copper-gold mine in Balochistan. Eight hostages are killed — one Australian, two South Africans and five Pakistanis — and all seven attackers are killed.
- **Middle East — F-16 downing.** The jet lost near Iran is now blamed on friendly fire: the first U.S. review points to another American fighter, while CENTCOM says the investigation is still open.
- **Ukraine — Redkino strike.** Ukrainian missiles and drones reportedly hit the Redkino chemical plant in Tver, which makes cruise-missile fuel. At least ten explosions are reported.
- **Gaza — another storm.** A third storm wave floods 11,000 more tents. In all, more than 103,000 tents have been flooded or damaged and over 220,000 people affected, with more rain coming.
- **China — weapon from space.** Reuters reports that China fired a projectile from its Shiyan-33 satellite at an Earth-launched missile in late October. A U.S. admiral calls the test "brazen".
- **USA — 300% tariff warning.** Trump renews his warning: firms that sell into the U.S. without building factories there face tariffs of up to 300%.

**Global signals:** U.S. stocks start trading 23 hours a day from tonight; the CIA chief says the U.S. needs no peace deal with Iran; floods sweep cars away in Portugal's Azores.

**Also today:** TSMC breaks ground on its fifth Arizona fab with Trump in attendance; MI6 chief Blaise Metreweli says over 600,000 Russian troops have been killed in Ukraine; the Saudi-led coalition strikes the Houthis after threats against Riyadh; Brazil's ex-president Bolsonaro leaves hospital.

## The files

- `entry.png` — the poster, 1024×1024, drawn in code.
- `render.py` — draws the poster with PIL: masthead, hero scene, six story cards, signals strip and ticker, every fact lettered on the image.
- `main.ts` — ships `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and checks it against the gate's picture caps.

Try it:

```sh
python3 render.py                          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
