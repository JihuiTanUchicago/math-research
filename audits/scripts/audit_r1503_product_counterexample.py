# Audit run 116. Counterexample family to C1402 (revised), C1403 (every j, including j = 1), C1406, C1407 and to the
# "cubic null bias" bound |E_p[(-1)^C]|^2 <= (1 - s^3/2)^nu (Sections 364 to 373 of proofs/MILESTONE_B_FILTERS_CLAUDE.md):
#   C_m = (x_1 + ... + x_m)(y_1 + ... + y_m)(z_1 + ... + z_m),  nu(C_m) = m,  Q = 0.
# M_T = h1 [L2 ^ L3] + h2 [L1 ^ L3] + h3 [L1 ^ L2], h_i = |T cap block i| mod 2, so rank(M_T) <= 2 for every T.
# Part 1: brute force for m = 1..4 (generic rank code): max X_T, and the zero rule
#         X_T = 0  iff  (T misses a block) or (all three block counts are even).
# Part 2: exact closed forms, smallest m at which each bound fails.
# Usage: python3 audit_r1503_product_counterexample.py
import itertools, math
from fractions import Fraction as Fr
def rank(rows, n):
    rows = list(rows); r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i] >> c & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> c & 1: rows[i] ^= rows[r]
        r += 1
    return r
def X(T, mons, n):
    a = [0] * n
    for mo in mons:
        for z in range(3):
            l, x, y = mo[z], mo[(z + 1) % 3], mo[(z + 2) % 3]
            if T >> l & 1: a[x] ^= 1 << y; a[y] ^= 1 << x
    return rank([a[i] & T for i in range(n) if T >> i & 1], n) // 2
for m in range(1, 5):
    n = 3 * m; mons = [(a, m + b, 2 * m + c) for a in range(m) for b in range(m) for c in range(m)]
    fam = [(i, m + i, 2 * m + i) for i in range(m)]            # m pairwise disjoint monomials, so nu >= m (and nu <= n/3 = m)
    assert all(f in mons for f in fam)
    mx = 0; bad = 0; zero_w = {}
    for T in range(1 << n):
        x = X(T, mons, n); mx = max(mx, x)
        t = [bin(T >> (i * m) & ((1 << m) - 1)).count('1') for i in range(3)]
        rule = (0 in t) or all(v % 2 == 0 for v in t)
        if (x == 0) != rule: bad += 1
    print(f"m = {m}: n = {n}, nu = {m}, max_T X_T = {mx}, violations of the zero rule: {bad} of {1 << n} sets")
def PZ(s, m):      # P(X_T = 0), exact
    a = (1 - s) ** m; e = (1 + (1 - 2 * s) ** m) / 2
    return 1 - (1 - a) ** 3 + (e - a) ** 3
def bias2(p, m):   # E_p[(-1)^C]^2, exact: P(L_i = 1) = (1 - (1 - 2p)^m)/2
    pi = (1 - (1 - 2 * p) ** m) / 2
    return (1 - 2 * pi ** 3) ** 2
print("smallest m with P(X_T = 0) > (1 - s^3)^m  (j = 1 case of C1403; pure fibre bound C1407 with nu = m, R empty, q = 0):")
for s in [Fr(1, 2), Fr(2, 5), Fr(3, 10), Fr(1, 4), Fr(1, 10)]:
    m = next(m for m in range(1, 100000) if PZ(s, m) > (1 - s ** 3) ** m)
    print(f"  s = {s}: m = {m} ({3 * m} variables): P(X = 0) = {float(PZ(s, m)):.6f} > {float((1 - s ** 3) ** m):.6f}")
print("smallest m with E_p[(-1)^C]^2 > (1 - s^3/2)^m, s = 2p(1 - p):")
for p in [0.5, 0.25, math.exp(-2)]:
    s = 2 * p * (1 - p)
    m = next(m for m in range(1, 100000) if bias2(p, m) > (1 - s ** 3 / 2) ** m)
    print(f"  p = {p:.4f} (s = {s:.4f}): m = {m}: {bias2(p, m):.6f} > {(1 - s ** 3 / 2) ** m:.6f}")
print("j = 2 (m >= 2): P(X_T >= 2) = 0 < P(Bin(m, s^3) >= 2) for every s > 0, since rank(M_T) <= 2.")
