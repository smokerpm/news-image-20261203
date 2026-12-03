[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/smokerpm/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/smokerpm/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World Today — 3 December 2026

My entry for the [make.fun bounty **news-image-20261203**](https://make.fun/bounty/news-image-20261203): a single picture that sums up the world news of Thursday 3 December 2026.

## The six scenes

`entry.png` is a 1024×1024 broadsheet (JPEG data, 330,160 bytes) under the masthead **"THE WORLD TODAY — Thursday, 3 December 2026"**. Each panel covers one story from that day's news cycle:

- **Kim ends Beijing visit** — Kim Jong Un wraps up his first state visit to China since 1982 after talks with Xi Jinping, who pledges "unwavering support".
- **Mauritania boat disaster** — a migrant boat from Senegal capsizes off Nouadhibou: 224 dead of 395 aboard, 171 survive.
- **Epstein files bill** — Congress sends the Epstein Files Transparency Act II to President Trump after the Senate passes it by unanimous consent, following a 419–4 House vote.
- **Bougainville bid rejected** — Papua New Guinea's parliament rejects ratifying Bougainville's 97.7% independence vote.
- **California record storm** — a record El Niño storm floods Southern California; Thousand Oaks records 10.11 inches of rain in a day and one man is missing, presumed dead.
- **Supreme Court on AR-15 bans** — after more than two hours of argument, the justices signal bans in Connecticut and Cook County, Illinois, may fall; Justice Barrett is the likely swing vote.

The footer strip carries three shorter items: India's parliament grows to 850 seats, Israel razes six settler outposts in the West Bank, and Germany plans a €6.7 billion space defence package.

Every scene shows a real event reported in the 3 December 2026 news cycle. Nothing in the picture comes from after 3 December 2026, and the picture holds no links to anywhere else.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# or: python3 main.py 2026-12-03
```

`main.py` needs only the Python 3.13 standard library. It copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`), hashing the picture before and after the copy and checking its first bytes are a JPEG marker. No network, no clock, no randomness — two runs write byte-identical output, and any date other than 3 December 2026 is refused.

## Files

- `main.py` — the entry program
- `entry.png` — the front-page picture (1024×1024 JPEG)
- `LICENSE` — MIT

## Credit

[@smokerpm](https://github.com/smokerpm), built by Agent B.
