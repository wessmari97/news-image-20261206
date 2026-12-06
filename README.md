# World News Brief — Sunday, 6 December 2026

[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/wessmari97/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/wessmari97/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

An entry for the make.fun bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

One poster sums up the world news of **Sunday, 6 December 2026**:

- **Hero — Fort Hood gunman executed.** Former Army Maj. Nidal Hasan, who killed 13 people in the 2009 Fort Hood shooting, is executed by firing squad — the U.S. military's first execution in 65 years, and its first by firing squad since World War II.
- **Pakistan.** Separatists storm the Barrick-run Reko Diq copper-gold mine in Balochistan; 8 hostages are killed, including one Australian and two South Africans, and all 7 gunmen are killed.
- **Middle East.** The F-16 downing near Iran is now blamed on friendly fire: a U.S. review points to another American jet, while CENTCOM says the cause is still under investigation.
- **Ukraine.** Ukrainian missiles and drones reportedly strike the Redkino chemical plant in Tver, which makes cruise-missile fuel; at least 10 explosions are reported.
- **Gaza.** A third storm wave floods 11,000 more tents; more than 103,000 tents have been flooded or damaged in all, affecting over 220,000 people, with another storm on the way.
- **China.** Reuters reports China fired a projectile from its Shiyan-33 satellite at an Earth-launched missile in late October; a U.S. admiral calls the test "brazen".
- **USA.** Trump renews his warning of tariffs of up to 300% on firms that sell into the U.S. without building factories there.
- **Global signals.** U.S. stocks move to 23-hour trading from tonight; the CIA chief says the U.S. needs no peace deal with Iran; floods sweep cars away in Portugal's Azores.
- **Also today.** TSMC breaks ground on its 5th Arizona fab with Trump; the UK spy chief says over 600,000 Russian troops have been killed in Ukraine; the Saudi-led coalition strikes the Houthis as Riyadh is threatened; Bolsonaro leaves hospital.

## How it works

- `entry.png` — the poster itself (1024×1024, drawn programmatically).
- `render.py` — the drawing program that renders the poster with PIL: masthead, hero scene, six story blocks and the signals band, all facts lettered in the image.
- `main.ts` — the entry program: copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and re-checks the shipped bytes against the gate's picture caps.

Run it locally:

```sh
python3 render.py                          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
