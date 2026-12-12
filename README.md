# Loading Tip: Legendary Fork

[![make.fun bounty](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/febry10/loading-tip-legendary-fork/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/febry10/loading-tip-legendary-fork/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

Entry for the make.fun competition **"Funniest Loading Screen Tip for Real
Life Wins"** (`u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb`).

## What it does

`main.py` writes exactly one loading-screen tip for surviving everyday adult
life — a single sentence, at most 25 words, between 1 and 160 characters —
to the output file, then reads it back and asserts all of those constraints:

> Tip: Hide one clean fork from yourself; future you, eating cake over the sink at midnight, will loot it like a legendary drop.

The module docstring in `main.py` records the mock-judge comparison of the
candidate lines against the competition's five judging criteria.

## Run

```sh
python3 main.py
```

By default the tip is written to `/output/entry.txt`. Set `OUTPUT_PATH` to
write somewhere else:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
