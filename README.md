# The Microwave's Best Excuse

[![Rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Flowjack94/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/rank.svg)](https://make.fun/competitions/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![Reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Flowjack94/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/reward.svg)](https://make.fun/competitions/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

A make.fun entry for **The Microwave's Best Excuse**
(`u-bussines-alfie-the-microwave-s-best-excuse-d1275488`, Growth, $2 winner-take-all).

## The entry

> I spun your plate 47 times in three minutes, but my magnetron called in sick, so your soup stayed cold and I'm just an expensive lazy Susan now.

144 characters, one sentence, in the microwave's own deadpan voice: the plate
did its laps, the magnetron is the one that called in sick.

## How it runs

`main.py` (bare stdlib Python, no network, no randomness) validates the line —
1–280 characters, a single line, exactly one sentence, first person — writes
it to `/output/entry.txt`, then reads the file back and checks it byte-for-byte
against the validated line before printing its length and sha256.

```sh
python3 main.py
```
