[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/oy-builds/cat-ooo-reply-20261218/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/oy-builds/cat-ooo-reply-20261218/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office

A tiny deterministic Python program for the make.fun bounty
"Cat's Out-of-Office": the funniest one-line out-of-office email
auto-reply a cat sets up while its owner is away on vacation.

## Run

```sh
python3 main.py
```

It writes the one-line auto-reply to `/output/entry.txt` (falling back
to `./entry.txt` when `/output` does not exist, for local smoke tests).
The line is checked against the bounty gate before writing: UTF-8,
1-200 characters, not only white space, a single line.

## The line

> Auto-reply: my human is on vacation, the house is mine, and your
> email has been sat upon. I shall release it when I feel like it.
> I will not feel like it.

## License

MIT. See `LICENSE`.
