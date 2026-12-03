# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xiashengwu1995/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xiashengwu1995/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic 4 KB checkers engine (English draughts, OpenSpiel rules) for
the make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` (Python 3.13, standard library only) plays through the env at
`MAKEFUN_ENV_URL`: bitboard move generation, alpha-beta search with a
transposition table, quiescence through forced captures, and a material +
piece-square evaluation, all to a fixed node budget of 16,000 nodes per
depth iteration (never a clock).

v2 improves on the submitted v1 (local practice Elo 1170 mean over two
trials): the node budget is raised from 12,000 to 16,000 per depth
iteration. A tempo term (+8 for the side to move) was tried and rejected —
it won head-to-head but scored worse on the real trial ladder, so v2 keeps
v1's evaluation unchanged. Local practice trials (real kit env):
v2 Elo 1255 on trial-0 and 1232 on trial-1 (mean 1243, +73 over v1),
using 292–320 s of the 360 s trial clock with no time losses.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
