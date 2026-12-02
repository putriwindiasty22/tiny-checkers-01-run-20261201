# Tiny Checkers — 4 KB Python checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/putriwindiasty22/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/putriwindiasty22/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for the
[make.fun bounty](https://make.fun/c/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python, 1 December 2026".
Referral code: `j9d1a2d9`.

## The engine

`main.py` (4,046 bytes) plays 8x8 English draughts through the
competition env: it asks the env for the game in play, then answers
every position with an iterative-deepening alpha-beta search under a
fixed node budget (never a clock, so a replay plays the same moves).
The search has a transposition table, capture-only quiescence past
the depth limit, and an evaluation of material (man 100, king 175)
plus advancement and king-centrality terms. It implements the
competition's rules exactly: compulsory captures with free choice,
multi-jumps that must continue, crowning ending the move, and the
40-ply no-capture draw.

## Run it locally

The engine talks to the env at `MAKEFUN_ENV_URL`:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

To grade it against the house ladder the way the server does, from
the unpacked kit directory:

```sh
node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver process
```

## Size

- `main.py`: 4,046 bytes (limit 4,096)
- Whole repository: under 8,192 bytes, no file over 4,096
- Python 3.13, standard library only; `main.py` reads no other file

## License

MIT — see [LICENSE](LICENSE).
