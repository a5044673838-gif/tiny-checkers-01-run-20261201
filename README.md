# Tiny checkers engine

A 4 KB English draughts (OpenSpiel dialect) engine in one Python file,
written for make.fun's "The strongest checkers engine in 4 KB of Python"
bounty. `main.py` is the whole engine: bitboard move generator (compulsory
captures, multi-jumps, crowning ends the move), negamax alpha-beta with a
transposition table, quiescence through forced captures, and a fixed
60,000-node budget per move (iterative deepening, depths 2-12). No clock,
no randomness: the same position always gets the same move, so trials
replay identically. It talks to the env at `MAKEFUN_ENV_URL` only.

## Run

`MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py`

## Licence

MIT, see LICENSE.
