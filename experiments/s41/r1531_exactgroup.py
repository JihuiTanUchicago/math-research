# Exact phi(g) = E 2^(-rank M_h[S,S]/2) for triangle parity on K_g, each edge independently in h (prob p), in S - h (prob p), outside S (1 - 2p).
import math, itertools
from fractions import Fraction
from r1528_sts import rank
p = math.exp(-2)
def phi(g):
    E = list(itertools.combinations(range(g), 2)); m = len(E); idx = {e: i for i, e in enumerate(E)}
    tri = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(g), 3)]
    tot = 0.0
    for st in itertools.product((0, 1, 2), repeat=m):  # 0 out, 1 in S - h, 2 in h
        pr = 1.0
        for x in st: pr *= (1 - 2 * p) if x == 0 else p
        rows = {}
        for t in tri:
            if all(st[i] for i in t):
                for i in range(3):
                    c = t[i]; a, b = [t[j] for j in range(3) if j != i]
                    if st[c] == 2:
                        rows[a] = rows.get(a, 0) ^ (1 << b); rows[b] = rows.get(b, 0) ^ (1 << a)
        r = rank(list(rows.values()))
        tot += pr * 2 ** (-r / 2)
    return tot
for g in (3, 4, 5):
    f = phi(g)
    print("g = %d: phi = %.6f, per-vertex rate ln(phi)/g = %.5f" % (g, f, math.log(f) / g))
print("star rate per vertex (|bias|^2): %.5f" % math.log(1 - 2 * p * p * (1 - 2 ** -0.5)))
