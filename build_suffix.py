# Build suffix.bin: 9**4 table. Entry for digit tuple (a,b,c,d) is the
# Lehmer-rank contribution of the last 4 digits relative to the remaining
# set (only their relative order matters): count of later digits smaller
# than each, weighted 6,2,1,0. Regen byte-identical.
t = bytearray(9**4)
for a in range(9):
    for b in range(9):
        for c in range(9):
            for d in range(9):
                rem = (a, b, c, d)
                t[a*729+b*81+c*9+d] = sum(
                    sum(1 for x in rem[i+1:] if x < rem[i]) * w
                    for i, w in enumerate((6, 2, 1, 0)))
open("suffix.bin", "wb").write(t)
