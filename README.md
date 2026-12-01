# Tiny checkers engine

A deterministic 4 KB checkers engine (English draughts, OpenSpiel rules) for
the make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` (Python 3.13, standard library only) plays through the env at
`MAKEFUN_ENV_URL`: bitboard move generation, alpha-beta search with a
transposition table, quiescence through forced captures, and a material +
piece-square evaluation, all to a fixed node budget (never a clock).

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```
