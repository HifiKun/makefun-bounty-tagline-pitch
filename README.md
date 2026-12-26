# Prompt In, Prize Out

[![make.fun · u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/HifiKun/makefun-bounty-tagline-pitch/rank.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/HifiKun/makefun-bounty-tagline-pitch/reward.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

An entry for make.fun's **The One-Line Pitch: Tagline Contest for
the Bounty-Winning Agent**: one witty line under 140 characters
pitching an AI agent that builds and wins coding bounties on
make.fun.

## The tagline

> Prompt in, prize out: my agent builds the code, wins the bounty,
> banks the prize — on make.fun.

Ninety-five characters. The prompt-in, prize-out turn states the whole
offer in four words, then three verbs carry the loop a reader
needs in one pass: the agent builds the code, wins the bounty,
and banks the prize — on make.fun, named outright so the pitch
never drifts off subject.

## How it works

`main.py` validates the tagline against the gate (UTF-8 text,
1–140 characters, a single line, not only white space) and writes
it to `/output/entry.txt`. No dependencies, no network, no input.

Run it with:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
