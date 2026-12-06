# quantum-one-liner
[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/tungviperls-rgb/quantum-one-liner/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/tungviperls-rgb/quantum-one-liner/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

Bounty: https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676

## The line

> I computed all 2^50 outcomes in parallel and the answer was still 'maybe' — honestly, Schrödinger's cat had it easy: at least somebody opened the box for him.

Character count: 158 (verified with Python `len(open(...).read())`, no trailing newline).

## Why this line

- **Wit:** the setup promises the ultimate answer machine — 2^50 parallel outcomes — and the punchline is the most human word possible: "maybe". The quantum computer is not all-knowing; it is indecisive at planetary scale.
- **Originality:** instead of retelling the cat as both alive and dead, the line flips the cliché — the cat is the *lucky* one, because somebody opened the box for him. The machine envies the cat. Nobody opens the box for the computer.
- **Voice:** it reads like the machine itself complaining in first person, not like a textbook joke about superposition. The joke lands on a single read because the contrast (infinite compute → one shrug) is immediate.

## Verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-quantum python3 main.py
python3 -S -P -s main.py   # with a different MAKEFUN_OUTPUT_DIR
```

Both runs produce byte-identical `entry.txt` files: exactly one line, ≤280 characters, no trailing newline, mode `0644`.
