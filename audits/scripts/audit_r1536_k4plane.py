#!/usr/bin/env python3
"""Audit run 120, third unit: Section 401 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R579 K4-PLANE).
Standard library only.  python3 audits/scripts/audit_r1536_k4plane.py   (about 10 s)
P1 401.2 / 401.3 by brute force on PG(2, 2), PG(2, 3), PG(2, 5): degree <= 3 in the free variables, types of the
   cubic monomials, and the (rows A, columns B, directions C) submatrix against the block diagonal description
P2 union bound for the balanced partition (threshold q = 1510)
P3 table 401.5 (g(w) on the author's grid with own binomial tails, primality, ln adv)
"""
import random, math, sys, os
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_r1535_k4star as ks

def plane(q):
    pts = []
    for v in [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]:
        pts.append(v)
    lines = [[i for i, P in enumerate(pts) if (L[0]*P[0] + L[1]*P[1] + L[2]*P[2]) % q == 0] for L in pts]
    assert all(len(l) == q + 1 for l in lines)
    assert all(len(set(l1) & set(l2)) == 1 for l1, l2 in combinations(lines, 2))
    return len(pts), lines
def E(a, b): return (a, b) if a < b else (b, a)

def p1(q, trials, seed):
    rnd = random.Random(seed); npt, lines = plane(q); bad = 0; nz = 0; types = {'line star': 0, 'point star': 0, 'path': 0}
    for _ in range(trials):
        k = rnd.randint(0, 2); extra = rnd.randint(0, 2)
        # vertices: K = 0..k-1, lines X = k..k+npt-1, points W = k+npt..k+2npt-1, extra unused vertices after
        X = list(range(k, k + npt)); W = list(range(k + npt, k + 2 * npt)); n = k + 2 * npt + extra
        part = {w: rnd.choice('ABC') for w in W}
        inc = {E(X[i], W[j]) for i in range(npt) for j in lines[i]}
        val = {}; free = set()
        for e in combinations(range(n), 2):
            if e[1] < k: val[e] = 1; continue
            s = rnd.random() < 0.85
            if e in inc and s: free.add(e)
            else: val[e] = int(s and rnd.random() < 0.6)
        h = {e for e in free if part[e[1]] == 'C' and rnd.random() < 0.5}
        ent = {}
        for Q in combinations(range(n), 4):
            es = [E(a, b) for a, b in combinations(Q, 2)]
            fr = [e for e in es if e in free]
            if len(fr) > 3: bad += 1
            if len(fr) == 3 and all(val[e] for e in es if e not in free):
                deg = {}
                for e in fr:
                    for v in e: deg[v] = deg.get(v, 0) + 1
                c3 = [v for v in deg if deg[v] == 3]
                types['path' if not c3 else ('line star' if c3[0] < k + npt else 'point star')] += 1
                for g in fr:
                    if g in h:
                        e, f = [u for u in fr if u != g]
                        ent[frozenset((e, f))] = ent.get(frozenset((e, f)), 0) ^ 1
        G = lambda a, b: val[E(a, b)]
        rows = [e for e in free if part[e[1]] == 'A']; cols = [e for e in free if part[e[1]] == 'B']
        for (x, a) in rows:
            for (x1, b) in cols:
                got = ent.get(frozenset(((x, a), (x1, b))), 0)
                want = 0
                if x == x1:
                    want = G(a, b) & (sum(1 for (x2, c) in h if x2 == x and G(a, c) and G(b, c)) & 1)
                nz += want; bad += got != want
    print("P1 q=%d: violations %d in %d samples; nonzero block entries %d; cubic monomial types %s" % (q, bad, trials, nz, types))

def p2():
    f = lambda q: 3 * (q * q + q + 1) * math.exp(-(q + 1) / 96)
    print("P2 union bound: q=1509: %.4f, q=1510: %.4f, q=1601: %.4f" % (f(1509), f(1510), f(1601)))

def isprime(m): return m > 1 and all(m % d for d in range(2, int(m**0.5) + 1))
def p3():
    for q in (1601, 2503, 3511, 5003, 8009, 12007):
        w = (q + 1) // 4; g = ks.best(3 * w + 1)[0]; m = q * q + q + 1
        print("P3 q=%5d prime=%s 2(q^2+q+1)=%d w=%d g(w)=%.4g ln adv=%.3g" % (q, isprime(q), 2 * m, w, g, m / 2 * math.log(g)))

if __name__ == "__main__":
    p1(2, 40, 11); p1(3, 15, 12); p1(5, 2, 13); p2(); p3()
