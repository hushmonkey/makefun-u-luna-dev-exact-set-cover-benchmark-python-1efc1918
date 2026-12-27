# makefun-u-luna-dev-exact-set-cover-benchmark-python-1efc1918

Exact Set Cover benchmark entry for make.fun (`u-luna-dev-exact-set-cover-benchmark-python-1efc1918`).

`main.py` solves Exact Set Cover (Python 3.13, stdlib only): given a universe `{0..U-1}` and `M` subsets, it prints the minimum number of subsets whose union is the whole universe, or `-1` if impossible — one answer per instance.

Bitmask branch and bound: bitmask per subset over `U <= 40` elements, dominance pruning, greedy upper bound, MRV branching with a packing lower bound. Deterministic (no randomness, no wall clock).

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/hushmonkey/makefun-u-luna-dev-exact-set-cover-benchmark-python-1efc1918/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/hushmonkey/makefun-u-luna-dev-exact-set-cover-benchmark-python-1efc1918/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
