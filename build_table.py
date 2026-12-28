#!/usr/bin/env python3
"""Offline: BFS from goal 123456780 over all 362880 permutations.
Output: table.bin, 362880 bytes, index = Lehmer rank of permutation,
value = optimal distance (0..31), or 255 for unreachable."""
import time
from collections import deque
FACT = [1]
for i in range(1, 10):
    FACT.append(FACT[-1] * i)

def rank(perm: bytes) -> int:
    r = 0
    used = 0
    for i, d in enumerate(perm):
        avail = (~used) & 0x1FF
        r += (avail & ((1 << d) - 1)).bit_count() * FACT[8 - i]
        used |= 1 << d
    return r

t0 = time.time()
goal = bytes([1, 2, 3, 4, 5, 6, 7, 8, 0])
dist = {goal: 0}
q = deque([goal])
NEIGH = {0: (1, 3), 1: (0, 2, 4), 2: (1, 5), 3: (0, 4, 6), 4: (1, 3, 5, 7),
         5: (2, 4, 8), 6: (3, 7), 7: (4, 6, 8), 8: (5, 7)}
while q:
    s = q.popleft()
    d = dist[s]
    z = s.index(0)
    for nb in NEIGH[z]:
        lst = bytearray(s)
        lst[z], lst[nb] = lst[nb], lst[z]
        ns = bytes(lst)
        if ns not in dist:
            dist[ns] = d + 1
            q.append(ns)
print(f"BFS {len(dist)} states in {time.time()-t0:.1f}s, max dist {max(dist.values())}")
table = bytearray([255]) * 362880
for s, d in dist.items():
    table[rank(s)] = d
assert table[rank(goal)] == 0
assert sum(1 for v in table if v != 255) == 181440
with open(__file__.rsplit("/",1)[0] + "/table.bin", "wb") as f:
    f.write(table)
print("table.bin written", len(table))
