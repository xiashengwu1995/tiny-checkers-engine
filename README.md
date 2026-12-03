# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xiashengwu1995/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xiashengwu1995/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Deterministic 4 KB checkers engine (English draughts, OpenSpiel rules) for the make.fun bounty. `main.py` (Python 3.13, stdlib only): bitboard move generation, alpha-beta + transposition table + capture quiescence, material + piece-square evaluation, fixed node budget of 16,000 per depth iteration.

v2 vs submitted v1 (local Elo 1170): node budget raised 12,000 → 16,000; a tempo term was tried and rejected (worse on the trial ladder). Local trials (real kit env): v2 Elo 1255 / 1232, mean 1243 (+73), 292–320 s of the 360 s clock, no time losses.
