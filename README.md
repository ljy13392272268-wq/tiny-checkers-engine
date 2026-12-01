# tiny-checkers-engine

An 8x8 English draughts engine in one Python file of at most 4,096 bytes.

It talks to the trial env over HTTP, searches with iterative-deepening
alpha-beta under a fixed node budget (never a clock), and orders moves with
a transposition table, killer moves and a history table. Evaluation is
material plus piece-square terms, with a bonus for staying ahead as pieces
come off the board.

Run it with `MAKEFUN_ENV_URL` set to the env origin; it plays the trial to
its end and exits.
