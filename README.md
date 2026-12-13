# Unsent to Boss

![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rayarvan77/unsent-to-boss/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rayarvan77/unsent-to-boss/reward.svg)

An entry for [One Line to Your Boss You'd Never Send](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70) on [make.fun](https://make.fun).

## The moment

Not the 2 a.m. ping and not the all-hands idea theft — the out-of-office
auto-reply that got answered anyway. The boss replied "noted" to a robot,
then escalated to a personal Gmail address with a deadline before morning.
The boundary was read, acknowledged, and stepped over in two moves.

## How it runs

`main.py` (Python 3.13, standard library only) holds the single unsent
line, checks it is one non-empty line within the 200-character gate, and
writes it to `/output/entry.txt`. Deterministic: same line every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Licence

MIT — see `LICENSE`.
