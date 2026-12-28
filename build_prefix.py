#!/usr/bin/env python3
"""Build prefix.bin: for every injective 4-digit sequence (base-9 key),
the Lehmer-rank contribution of the first 4 digits,
sum_{i<4} cnt_i * FACT[8-i]. main.py looks this up instead of looping
the first 4 digits. Regenerating is byte-identical to the committed file."""
import itertools, struct

_FACT = (1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880)
table = [0] * (9 ** 4)
for seq in itertools.permutations(range(9), 4):
    used = 0
    r = 0
    for i, d in enumerate(seq):
        avail = (~used) & 0x1FF
        r += (avail & ((1 << d) - 1)).bit_count() * _FACT[8 - i]
        used |= 1 << d
    table[seq[0] * 729 + seq[1] * 81 + seq[2] * 9 + seq[3]] = r
with open("prefix.bin", "wb") as f:
    f.write(struct.pack("<%dI" % len(table), *table))
