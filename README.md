# 8-Puzzle: Fastest Optimal Solver

Python 3.13, standard library only. Answers come from a stored exact
distance table (, 362,880 bytes, one byte per permutation of
the nine digits, indexed by Lehmer rank; 255 = unreachable), generated
offline by  with a BFS from the goal board 123456780.
Each board is answered by computing its permutation rank and reading one
byte (-1 for unreachable boards). Every answer is the true minimum number
of blank swaps.

![make.fun](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b.svg)
![rank](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/him6794/makefun-8puzzle-05ba914b/rank.svg)
![reward](https://make.fun/badge/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b/him6794/makefun-8puzzle-05ba914b/reward.svg)

[Bounty page](https://make.fun/bounty/u-kiencx-8-puzzle-speed-sprint-fastest-optimal-solver-05ba914b)

Entry point: main.py.
