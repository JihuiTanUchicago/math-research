# Audit run 147 (R779, question C1522b "are two modified witnesses always enough?"). A modified witness changes one
# row of the evaluation matrix N on R_2, so at least corank(N) modifications are needed. This script computes
# corank N for direct sums of the cyclic forms C_L (B(e_i, e_(i+1)) = e_i, indices mod L inside each block) and then
# repairs greedily (one row at a time, any target in im M_x that raises the rank). No code shared with the C program.
import sys
def analyze(blocks):
    d = sum(blocks); bee = {}; off = 0
    for L in blocks:
        for i in range(L):
            a, b = off + i, off + (i + 1) % L; bee[(a, b)] = bee[(b, a)] = 1 << a
        off += L
    Bb = [[(1 << i) if i == j else bee.get((i, j), 0) for j in range(d)] for i in range(d)]
    def Mcols(x):
        cols = [0] * d
        for i in range(d):
            if (x >> i) & 1:
                for j in range(d): cols[j] ^= Bb[i][j]
        return cols
    def rank(vs):
        piv = {}; k = 0
        for v in vs:
            while v:
                h = v.bit_length()
                if h not in piv: piv[h] = v; k += 1; break
                v ^= piv[h]
        return k
    R2 = []; cols = {}
    for x in range(1 << d):
        c = Mcols(x)
        if rank(c) <= 2: R2.append(x); cols[x] = c
    def B(x, y):
        r = 0
        for j in range(d):
            if (y >> j) & 1: r ^= cols[x][j]
        return r
    val = {x: [B(x, y) for y in R2] for x in R2}
    def row(x, w): return sum(1 << k for k, v in enumerate(val[x]) if v == w)
    rows = {x: row(x, x) for x in R2}
    m = len(R2); r0 = rank(list(rows.values())); mods = 0; r = r0
    while r < m:
        done = False
        for x in R2:
            for w in set(val[x]) - {x}:
                old = rows[x]; rows[x] = row(x, w); r2 = rank(list(rows.values()))
                if r2 > r: r = r2; mods += 1; done = True; break
                rows[x] = old
            if done: break
        if not done: break
    print("blocks %s: d = %d, N_2 = %d (binomial %d), corank N = %d, greedy repair: rank %d of %d after %d modified witnesses"
          % (blocks, d, m, 1 + d + d * (d - 1) // 2, m - r0, r, m, mods))
for blocks in ([3], [4], [3, 3], [3, 4], [5, 3], [3, 3, 3], [4, 4, 4], [3, 3, 3, 3]): analyze(blocks)
