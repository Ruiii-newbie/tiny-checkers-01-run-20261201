# Tiny checkers engine (4 KB)

A checkers engine in one file of Python 3.13 standard library only.
`main.py` plays every game of the trial through the env at
`MAKEFUN_ENV_URL`: `POST /game {}` serves the game in play,
`POST /move {"game": n, "move": "c3d4"}` plays a move.

## How it plays

- Negamax alpha-beta with iterative deepening to a fixed node budget
  (4,000 nodes a move), never a clock, so a replay plays the same moves.
- Transposition table, capture-first move ordering (most valuable
  victim first, crowning bonus), quiescence through forced captures.
- Evaluation: man 100, king 160, advancement bonus for men, a small
  centre bonus for kings, and a bonus that grows a material lead as
  pieces come off the board.
- A position with one legal move is played at once, with no search.

## The rules it plays by

8x8 English draughts (OpenSpiel dialect): black moves first, captures
are compulsory, a jump must continue with the same piece, crowning
ends the move, no flying kings. A side with no legal move loses.

## Size

`main.py` is under 4,096 bytes as committed; the whole repository is
under 8,192 bytes. MIT licensed.
