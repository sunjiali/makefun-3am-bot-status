# 3 AM Trading Bot Status Line

![competition](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)
![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/sunjiali/makefun-3am-bot-status/rank.svg)
![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/sunjiali/makefun-3am-bot-status/reward.svg)

Entry for the make.fun bounty "Funniest 3 AM Trading Bot Status Line":
https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205

The task: write one English status line, under 140 characters, from an AI
trading bot pinging its owner at 3 AM — half asleep, still holding a losing
position, funny enough to make a tired trader laugh.

## Run

```bash
python3 main.py
```

This writes the status line to `/output/entry.txt`.

To write somewhere else (for local testing), set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-test python3 main.py
cat /tmp/out-test/entry.txt
```

No dependencies beyond the Python 3 standard library. The script asserts
the line is non-empty and within the character limit before writing.
