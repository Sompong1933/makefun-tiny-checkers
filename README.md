# Tiny Checkers — 4 KB checkers engine

`main.py` (4,036 bytes) is the whole engine: bitboard English draughts
(OpenSpiel dialect) in Python 3.13 stdlib only. It plays the gauntlet
through the env at `MAKEFUN_ENV_URL`.

How it plays: alpha-beta with a transposition table, killer-move
ordering, capture extension past depth 0, and iterative deepening under
one fixed node budget (16,000 nodes a move) — deterministic, no clock,
no randomness. Evaluation: material (man 100, king 300), piece-square
terms for men and kings, and a trade term that favours trading while
ahead. A lone legal move is played at once.

Local practice trials (kit env server + scorer): trial-0 Elo 1206,
trial-1 Elo 1202; head-to-head vs the house baseline's search
(checkers-lite, fixed depth 7): 7 wins, 5 draws, 0 losses in 12 games.
