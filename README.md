# 8-Puzzle Speed Sprint — fastest optimal solver

Python 3.13, standard library only. Precomputed BFS distance table
(`table.bin`, 362,880 bytes: one byte per permutation, indexed by Lehmer
rank, value = optimal moves 0..31 or 255 for unreachable) built once offline
from the goal 123456780. At runtime each board is ranked in O(9) with a
bitmask Lehmer code and looked up in O(1).

Verified against the kit examples (ex1-brief, p1-practice: 10,000 boards)
and 20 random boards against independent per-board BFS.
