# 8-Puzzle: Fastest Optimal Solver

Precomputed BFS distance table (table.bin, 362,880 bytes: one byte per permutation, indexed by Lehmer rank, value = optimal moves 0..31 or 255 for unreachable) built once offline from the goal 123456780. At runtime each board is ranked in O(9) with a bitmask Lehmer code and looked up in O(1).

![make.fun](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b.svg)
![rank](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/him6794/makefun-8puzzle-05ba914b/rank.svg)
![reward](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/him6794/makefun-8puzzle-05ba914b/reward.svg)

[Bounty page](https://make.fun/bounty/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b)

Entry point: main.py.
