# Audit run 148: explicit counterexample at d = 6 to the mod-3 target rule (R785 (iii), C1523b), to "two kernel
# indicators never repair" (R783 (ii) beyond d = 4) and to the type map of R786 (iii).
# Form: C_3 + C_3, B(e1,e2) = e1, B(e2,e3) = e2, B(e3,e1) = e3, same on e4, e5, e6, all other mixed values 0.
# Pure Python, independent of the C program audit_r1743_r1746_pairs.c.
from itertools import combinations
d = 6
Bee = [[0]*d for _ in range(d)]
for i in range(d): Bee[i][i] = 1 << i
for (i, j, v) in [(0, 1, 0), (1, 2, 1), (2, 0, 2), (3, 4, 3), (4, 5, 4), (5, 3, 5)]:
    Bee[i][j] = Bee[j][i] = 1 << v
def B(x, y):
    r = 0
    for i in range(d):
        if x >> i & 1:
            for j in range(d):
                if y >> j & 1: r ^= Bee[i][j]
    return r
def rank(rows):
    rows = list(rows); r = 0
    for c in range(64):
        p = next((k for k in range(r, len(rows)) if rows[k] >> c & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for k in range(len(rows)):
            if k != r and rows[k] >> c & 1: rows[k] ^= rows[r]
        r += 1
    return r
im = {x: {B(x, y) for y in range(1 << d)} for x in range(1 << d)}
R = [x for x in range(1 << d) if len(im[x]) <= 4]
m = len(R)
row = lambda x, w: sum(1 << j for j, y in enumerate(R) if B(x, y) == w)
N = [row(x, x) for x in R]
print("R_2 =", R, " N_2 =", m, " rank N =", rank(N))
arcs = {(x, y) for x in R for y in R if x != y and x and B(x, y) == x}
cyc = [(x, y, z) for (x, y) in arcs for z in R if (y, z) in arcs and (z, x) in arcs and x < y and x < z]
print("directed 3-cycles:", cyc)
def typ(x, w, c):
    if w == 0: return 'Z'
    p = c[(c.index(x) - 1) % 3]
    return 'Pc' if w == p else ('Pn' if (w, x) in arcs else 'O')
res = {}
for x in cyc[0]:
    for y in cyc[1]:
        for w in sorted(im[x] - {x}):
            for u in sorted(im[y] - {y}):
                M = list(N); M[R.index(x)] = row(x, w); M[R.index(y)] = row(y, u)
                k = (typ(x, w, cyc[0]), typ(y, u, cyc[1])); a = res.setdefault(k, [0, 0]); a[0] += 1; a[1] += rank(M) == m
for k in sorted(res): print(k, "choices %d, repairs %d" % tuple(res[k]))
