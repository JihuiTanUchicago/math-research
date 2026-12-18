#!/usr/bin/env python3
"""Audit pass 2, row 23: export the product table of the annihilator of Q_G (degree 2, modulo I) for the C search
audit_item23_pass2_search.c.  Both factors of Q_G = R R' (mod I) lie in the annihilator: R Q = R R R' = 0 and
R' Q = R R' R' = 0 because squares of 2-forms vanish over F_2.  Output on stdout: name, d, number of quartic
coordinates, target, then the d x d table R_k R_j mod I (hex).  Second AI audit; not a proof."""
import sys, itertools
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import audit_item23 as A

def comp(N, edges):
    E = set(tuple(sorted(e)) for e in edges)
    return [q for q in itertools.combinations(range(N), 2) if q not in E]
cyc = lambda n: [(i, (i + 1) % n) for i in range(n)]
MOSER = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (0, 5), (4, 5), (4, 6), (5, 6), (3, 6)]
CASES = {"C7": (7, cyc(7)), "C7+chord02": (7, cyc(7) + [(0, 2)]), "C7+chord03": (7, cyc(7) + [(0, 3)]),
         "coMoser": (7, comp(7, MOSER)), "coC7": (7, comp(7, cyc(7))),
         }

def export(name):
    N, edges = CASES[name]
    x, y, p, inI, Q = A.graph_data(N, edges)
    red = lambda S: {m for m in S if not inI(m)}
    Qr = red(Q)
    q2 = [m for m in ((1 << a) | (1 << b) for a, b in itertools.combinations(range(2 * N), 2)) if not inI(m)]
    idx6 = {}; cols = []
    for q in q2:
        v = 0
        for m in red(A.mul(Qr, {q})): v |= 1 << idx6.setdefault(m, len(idx6))
        cols.append(v)
    basis = {}; null = []
    for i, v in enumerate(cols):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h][0]; c ^= basis[h][1]
            else: basis[h] = (v, c); break
        else: null.append(c)
    Rk = [{q2[k] for k in range(len(q2)) if c >> k & 1} for c in null]
    idx4 = {}
    def e4(S):
        v = 0
        for m in S: v |= 1 << idx4.setdefault(m, len(idx4))
        return v
    tgt = e4(Qr)
    tab = [[e4(red(A.mul(Rk[k], Rk[j]))) for j in range(len(Rk))] for k in range(len(Rk))]
    for k in range(len(Rk)):
        assert tab[k][k] == 0 and all(tab[k][j] == tab[j][k] for j in range(len(Rk)))
    print(name, len(Rk), len(idx4), "alpha", A.alpha(N, edges), "mr", A.mr(N, edges), "c3", int(A.complement_3colourable(N, edges)))
    print("%x" % tgt)
    for row in tab: print(" ".join("%x" % v for v in row))

if __name__ == "__main__":
    for nm in ARGS: export(nm)
