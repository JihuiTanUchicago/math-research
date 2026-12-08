"""Round 1581: R623 checks.
(1) RESTRICTED-ARANK identity: for a cubic P (3-sets) and S, h uniform subset of S,
    E_h 2^(-rank M_h[S,S]) = P_(x,y subsets of S)(T(x, y, e_g) = 0 for all g in S),
    T(x,y,e_g) = sum over monomials {u,v,g} of (x_u y_v + x_v y_u).
(2) PRODUCT-CUBIC block formula: P = sum M1[a,b] M2[b,c] x_a y_b z_c; for h subset of S the
    X_S x Y_S block of M_h equals M1[a,b] w_b with w = M2[Y_S, Z_S] h_Z.
"""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1561_private import slices
rng = random.Random(1581)
def par(x): return bin(x).count('1') & 1
bad = 0; n = 0
for _ in range(30):
    N = rng.randint(4, 7)
    P = [(1 << a) | (1 << b) | (1 << c) for a, b, c in itertools.combinations(range(N), 3) if rng.random() < 0.4]
    Ba = slices(P, N)
    S = [v for v in range(N) if rng.random() < 0.8]
    Sm = sum(1 << v for v in S)
    lhs = 0.0
    for r in range(len(S) + 1):
        for hs in itertools.combinations(S, r):
            rows = []
            for u in S:
                x = 0
                for g in hs: x ^= Ba[g][u]
                rows.append(x & Sm)
            lhs += 2.0 ** (-rank_big(rows))
    lhs /= 2 ** len(S)
    cnt = 0
    subs = [sum(1 << S[i] for i in range(len(S)) if t >> i & 1) for t in range(1 << len(S))]
    for x in subs:
        for y in subs:
            ok = True
            for g in S:
                # T(x,y,e_g) = x^T Q_g y
                s = 0
                for u in S:
                    if x >> u & 1: s ^= par(Ba[g][u] & y)
                if s: ok = False; break
            cnt += ok
    rhs = cnt / 4 ** len(S)
    n += 1
    if abs(lhs - rhs) > 1e-9: bad += 1; print('FAIL1', lhs, rhs)
print('(1) RESTRICTED-ARANK identity: %d instances, failures %d' % (n, bad))
bad2 = 0; n2 = 0
for _ in range(30):
    m = rng.randint(2, 4)
    X = list(range(m)); Y = list(range(m, 2 * m)); Z = list(range(2 * m, 3 * m)); N = 3 * m
    M1 = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
    M2 = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
    P = [(1 << X[a]) | (1 << Y[b]) | (1 << Z[c]) for a in range(m) for b in range(m) for c in range(m) if M1[a][b] and M2[b][c]]
    Ba = slices(P, N)
    S = [v for v in range(N) if rng.random() < 0.8]
    h = [v for v in S if rng.random() < 0.5]
    XS = [a for a in range(m) if X[a] in S]; YS = [b for b in range(m) if Y[b] in S]; ZS = [c for c in range(m) if Z[c] in S]
    hZ = [c for c in ZS if Z[c] in h]
    w = [sum(M2[b][c] for c in hZ) & 1 for b in range(m)]
    for a in XS:
        row = 0
        for g in h: row ^= Ba[g][X[a]]
        for b in YS:
            n2 += 1
            if (row >> Y[b] & 1) != (M1[a][b] & w[b]): bad2 += 1
print('(2) PRODUCT-CUBIC block formula: %d entries, failures %d' % (n2, bad2))
