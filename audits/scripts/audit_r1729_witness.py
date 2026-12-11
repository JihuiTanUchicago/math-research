# Audit run 147: independent check (no shared code with audit_r1729_r1734_arcs.c) of one explicit d = 5 normal form
# with def > 0 and L = 2 < d (counterexample to the dichotomy C1519b, R769), found by the mode "l2".
# B(e_i, e_j) for i < j (bit k-1 of the value = coefficient a[k][i][j]); B(e_i, e_i) = e_i.
import itertools
d = 5
bee = {(1, 2): 31, (3, 4): 31, (3, 5): 15, (4, 5): 6}
def Bee(i, j):
    if i == j: return 1 << (i - 1)
    return bee.get((min(i, j), max(i, j)), 0)
def B(x, y):
    r = 0
    for i in range(1, d + 1):
        for j in range(1, d + 1):
            if (x >> (i - 1)) & 1 and (y >> (j - 1)) & 1: r ^= Bee(i, j)
    return r
def rank(rows):
    piv = {}; k = 0
    for v in rows:
        while v:
            h = v.bit_length()
            if h not in piv: piv[h] = v; k += 1; break
            v ^= piv[h]
    return k
def rows(x):  # row k of M_x: bit j = k-th coordinate of B(x, e_j)
    return [sum((((B(x, 1 << j) >> k) & 1) << j) for j in range(d)) for k in range(d)]
assert all(B(x, x) == x for x in range(32)) and all(B(x, y) == B(y, x) for x in range(32) for y in range(32))
R2 = [x for x in range(32) if rank(rows(x)) <= 2]
print("R_2 =", R2, "ranks", [rank(rows(x)) for x in R2])
allrows = [r for x in R2 for r in rows(x)]
print("L =", rank(allrows), "row spaces:", [sorted(set(r for r in rows(x) if r)) for x in R2 if x])
print("ranks of M_x, x not in R_2: min", min(rank(rows(x)) for x in range(32) if x not in R2))
