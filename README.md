# 8-Puzzle: Fastest Optimal Solver

Python 3.13, standard library only. At startup the program runs a BFS from
the goal board 123456780 over all 181,440 reachable boards, building an
exact distance table once (~0.3s), then answers each board with an O(1)
dictionary lookup (-1 for unreachable boards). No table is stored in the
repository; every answer is the true minimum number of blank swaps.

![make.fun](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b.svg)
![rank](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/him6794/makefun-8puzzle-05ba914b/rank.svg)
![reward](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/him6794/makefun-8puzzle-05ba914b/reward.svg)

[Bounty page](https://make.fun/bounty/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b)

Entry point: main.py.
