# tiny-checkers-engine v2 — build notes

- Search: node budget per depth iteration 12,000 → 16,000. Same alpha-beta + transposition table + capture quiescence + history heuristic, same evaluation. Deterministic (fixed node budget, never a clock).
- Tempo term (+8cp for side to move) tried and REJECTED: won head-to-head but scored worse on the trial ladder (mean Elo 1125 vs v1's 1170).
- Golfing to stay ≤ 4,096 bytes (main.py 4,052): M/K tables computed from formulas at import (verified identical), direction deltas from the direction index, `B(x)` helper for `x.bit_length()-1`.

Local trials (real kit env server, 24 games each, adaptive gauntlet): v1 Elo 1161/1179 (mean 1170); v2 final Elo 1255/1232 (mean 1243, +73); v2 L14000 single trial 1154. Clock at L16000: 292–320 s of 360 s, max move ~3 s, no time losses. Golfed main.py verified move-identical to the readable dev engine on trial-0 positions, 300 random positions, and a 30-position sample.
