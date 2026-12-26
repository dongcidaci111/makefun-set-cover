# Set Cover Blitz: Minimum Subsets in Least CPU

[![make.fun competition](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/dongcidaci111/makefun-set-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/dongcidaci111/makefun-set-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

An exact minimum set cover solver for the make.fun bounty
[Set Cover Blitz: Minimum Subsets in Least CPU](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499):
a batch of instances (universe up to 40 elements, up to 64 subsets
each) in, the fewest subsets covering each universe — or -1 when some
element is in no subset — out, one answer per line. It reads the
single file in the input directory (`MAKEFUN_INPUT_DIR`, default
`/input`) and writes the answers to the matching `.out` file in the
output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).

Subsets are int bitmasks. Dominated subsets are dropped first. A
greedy packing of elements no two of which share a subset gives a
lower bound; a greedy cover with redundant subsets removed, tightened
by a small beam search, gives an upper bound. The exact optimum is
then proved by iterative-deepening depth-first search branching on
the uncovered element contained in the fewest subsets, pruned by the
packing bound and a memo of failed uncovered masks. On the kit's
public examples the whole process runs in about 0.1–0.2 seconds.

Run it:

```sh
python3 main.py
```
