# Tiny Checkers

A checkers engine in under 4 KB of Python for make.fun's
"The strongest checkers engine in 4 KB of Python" bounty.

`main.py` is the whole engine: bitboard move generation (compulsory
captures, multi-jumps, crowning ends the move), alpha-beta search with a
transposition table and capture quiescence under a fixed node budget
(30,000 nodes a move, never a clock), and material + piece-square
evaluation. It talks to the contest env over HTTP (`POST /game`,
`POST /move`) and plays every game of the trial.

Run locally against the kit's practice trial with:

    node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver docker

MIT licensed.
