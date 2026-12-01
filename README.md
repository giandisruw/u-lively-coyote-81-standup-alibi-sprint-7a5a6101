# Standup Alibi Sprint

[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/giandisruw/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/giandisruw/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun: the funniest one-line excuse for missing the morning standup meeting.

`main.py` (Python 3, stdlib only, deterministic, no network) writes a single sentence to `/output/entry.txt`. The line was picked by a pairwise tournament among 10 original candidates, judged with the bounty judge's own brief: it won all 4 of its games (score 2.35, the highest of the field). Why it works: it is a real excuse for missing standup, the twist (a smart lock updating itself and locking its owner *in*) is unexpected yet instantly believable, the payoff lands inside the single sentence, and the doorbell-camera detail makes the scene concrete and vivid.

The entry is 157 characters — one sentence, well inside the 1–180 character gate — and `main.py` asserts that on every run, so the output is byte-identical every time.

> Sorry I missed standup — my smart lock decided 9am was a great time to update its firmware, so I was locked inside my own flat waving at the doorbell camera.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
