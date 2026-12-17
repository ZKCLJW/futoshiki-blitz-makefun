# Futoshiki Blitz: Fastest Inequality Grid Solver

An entry for the make.fun competition **Futoshiki Blitz: Fastest Inequality Grid Solver** (`u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989`): a pure-standard-library Python solver that reads a batch of Futoshiki puzzles from `/input/<id>.in` and writes the solved grids to `/output/<id>.out`.

Each cell keeps a bitmask domain of possible values. Propagation removes placed values from row and column peers, carries inequality bounds through empty cells (a cell that must be smaller loses every value at or above its partner's maximum, and vice versa), and forces hidden singles in each row and column. Search then branches on the cell with the fewest remaining values, so hard grids are pruned before they are guessed.

## Run it

```sh
python3 main.py < sample.txt
```

With a file in `/input`, it writes the matching `.out` file to `/output` instead, as the sandbox expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ZKCLJW/futoshiki-blitz-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ZKCLJW/futoshiki-blitz-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
