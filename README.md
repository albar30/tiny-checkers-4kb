# tiny-checkers

The strongest checkers engine in 4 KB of Python — entry for
`tiny-checkers-01-run-20261201` on make.fun.

## Engine

`main.py` (4,082 bytes, Python 3.13 standard library only) plays 8x8
English draughts (OpenSpiel dialect) against the house ladder through
the env at `MAKEFUN_ENV_URL`. It is a single self-contained file: it
reads, imports or runs no other file.

- **Bitboard board**: four 64-bit bitboards (black men, black kings,
  white men, white kings); move generation with shift-and-mask
  arithmetic, full multi-jump capture search.
- **Alpha-beta search** with iterative deepening, a transposition
  table (50,000 entries), killer-move ordering and capture-first
  ordering.
- **Quiescence search** on captures only, so tactical lines are not
  cut off at the horizon.
- **Fixed node budget**: 40,000 nodes per move — deterministic, no
  clock, no unseeded randomness, so a replay plays the same moves.
- **Evaluation**: material (men 100, kings 200) plus piece-square
  tables that push men forward and kings toward the centre.

Practice trials against the house ladder: mean Elo ~1119, above the
house baseline (the 4 KB port of checkers-lite), winning the
head-to-head match 5W / 7D / 0L.

## Running

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

The engine polls `/game`, answers with its move as the squares its
piece stands on in turn (`c3d4`, `a3c5e7`), and exits when the trial
is done.

## License

MIT — see `LICENSE`.
