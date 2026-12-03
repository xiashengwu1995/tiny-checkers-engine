# tiny-checkers-engine v2 — build notes

## What changed vs the submitted v1 (2026-12-01)

- Search: node budget per depth iteration raised 12,000 -> 16,000.
  Same alpha-beta + transposition table + capture quiescence + history
  heuristic, same evaluation. Still deterministic (fixed node budget,
  never a clock).
- A tempo term (+8cp for the side to move) was tried first and REJECTED:
  it won head-to-head but scored worse on the real trial ladder
  (mean Elo 1125 over trial-0/1, below v1's 1170), so v2 keeps v1's
  evaluation byte-for-byte.
- Golfing to stay <= 4,096 bytes (v2 main.py is 4,052 bytes):
  piece-square tables M/K are now computed from their formulas at import
  instead of 32-entry literals (verified identical), direction deltas
  are computed from the direction index, and a `B(x)` helper replaces
  the repeated `x.bit_length()-1` idiom.

## Local measurements (this machine, Python 3.12, real kit env server)

Practice trials, adaptive gauntlet, 24 games each (house seed redrawn
per run, so one trial has roughly +/-50-80 Elo of noise):

| engine | trial-0 Elo | trial-1 Elo | mean | clock used |
|---|---|---|---|---|
| v1 (L12000) | 1161 (6W 10D 8L) | 1179 (1W 18D 5L) | 1170 | 207 s |
| v2 tempo, L16000 | 1134 (5W 12D 7L) | 1117 (2W 14D 8L) | 1125 | 272 s |
| v2 final, L16000 | 1255 (8W 11D 5L) | 1232 (6W 12D 6L) | 1243 | 292-320 s |
| v2 L14000 (check) | 1154 (4W 13D 7L) | — | — | 264 s |

Head-to-head, same ballots, alternating colours (12 games each):
v2-with-tempo at 20,000 nodes beat v1 7W 4D 1L; tempo alone at
12,000 nodes beat v1 4W 6D 2L. Head-to-head favoured the tempo term,
but the real ladder trials did not, and the trials are the metric
that counts — tempo was dropped.

Clock note: at L16000 the engine uses 292-320 s of the 360 s trial
clock (40-68 s spare, max single move ~3 s vs the 10 s limit, no time
losses in any trial). L14000 was measured as a safer fallback (264 s)
but its single trial scored lower (1154), most plausibly a bad house
seed; L16000 was kept for the higher two-trial mean.

Golfed main.py verified move-identical to the readable dev engine on
all trial-0 positions, 300 random positions, and a 30-position
chosen-move sample (and re-checked on the start position for the
final file).
