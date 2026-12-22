#!/usr/bin/env python3
"""Audit run 357, row 26c-5zq pass 2 (rounds 1305 to 1309; Sections 165 to 169 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md and the run 88 revision).  Standard library only.

Independent route for auditor Lemmas DEC1', DEC1'' (run 88) and for Lemma PAR (R361) with a
perturbation: everything is computed in the APPLICATION (full triangle count of a graph on n
vertices, all pairs touching K fixed at a random realization, the other pairs i.i.d.), not on the
abstract form S = Q(y) + sum lambda_u y_u + M.

mode dec: |E e^(i theta (T + L))|^2 <= D'(theta) <= bound of DEC1'' for a grid of theta, with L a
          random integer linear statistic of the pairs not touching v; control: the original
          display D(theta) = D'(2 theta) of R360.
mode par: |E (-1)^(T + L)| <= E_{X'} 2^(-rank A(X') / 2) at p' = 1/2 with L an ARBITRARY integer
          function of the pairs not touching v (random table); control: L depending on the star.
"""
import sys, math, cmath, random
from itertools import combinations, product

def setup(n, K, v, seed, p):
    rnd = random.Random(seed)
    pairs = list(combinations(range(n), 2))
    fixed = {e: (1 if rnd.random() < p else 0) for e in pairs if e[0] in K or e[1] in K}
    free = [e for e in pairs if e not in fixed]
    tri = list(combinations(range(n), 3))
    return pairs, fixed, free, tri

def tcount(adj, tri):
    return sum(1 for (a, b, c) in tri if adj[a, b] and adj[a, c] and adj[b, c])

def dec():
  for n, K, parts, seeds in ((3, (), (((1,), (2,)),), (1,)), (8, (6, 7), (((1, 2), (3, 4, 5)), ((1, 2, 3), (4, 5))), (1, 2))):
    v = 0
    worst = 0.0; worst2 = 0.0; viol = 0; viol_orig = 0; tests = 0
    for (pn, pd) in ((1, 2), (1, 3), (2, 3)):
        p = pn / pd; q = 1 - p
        for A, B in parts:
            for seed in seeds:
                rnd = random.Random(100 + seed)
                pairs, fixed, free, tri = setup(n, K, v, seed, p)
                lam = {e: (rnd.randint(-3, 3) if v not in e and seed == 2 else 0) for e in pairs}
                hist = {}
                for bits in product((0, 1), repeat=len(free)):
                    adj = dict(fixed); adj.update(zip(free, bits))
                    w = 1.0
                    for b in bits: w *= p if b else q
                    S = tcount(adj, tri) + sum(lam[e] * adj[e] for e in pairs)
                    hist[S] = hist.get(S, 0.0) + w
                assert abs(sum(hist.values()) - 1) < 1e-9
                # exact D'
                m = len(A)
                def Dp(theta):
                    tot = 0.0
                    for y in product((0, 1), repeat=m):
                        for y2 in product((0, 1), repeat=m):
                            d = [y[i] - y2[i] for i in range(m)]
                            wy = 1.0
                            for t in y + y2: wy *= p if t else q
                            # a_u i.i.d. over u in B: E_Z |q + p e^(i theta a)| to the power |B|
                            e1 = 0.0
                            for zrow in product((0, 1), repeat=m):
                                wz = 1.0
                                for t in zrow: wz *= p if t else q
                                a = sum(zrow[i] * d[i] for i in range(m))
                                e1 += wz * abs(q + p * cmath.exp(1j * theta * a))
                            tot += wy * e1 ** len(B)
                    return tot
                for i in range(1, 97):
                    theta = math.pi * i / 96
                    phi2 = abs(sum(w * cmath.exp(1j * theta * s) for s, w in hist.items())) ** 2
                    D1 = Dp(theta)
                    bound = math.exp(-p * q * m / 4) + math.exp(-p * q * len(B) * (1 - math.exp(-2 * (p * q) ** 2 * m * theta ** 2 / math.pi ** 2)))
                    tests += 1
                    if phi2 > D1 + 1e-12: viol += 1
                    if D1 > bound + 1e-12: viol += 1
                    if phi2 > Dp(2 * theta) + 1e-12: viol_orig += 1
                    worst = max(worst, phi2 / D1); worst2 = max(worst2, D1 / bound)
    print(f"dec n={n} |K|={len(K)}: {tests} (case, theta) tests; violations of DEC1' or DEC1'': {viol}; max |phi|^2/D' = {worst:.4f}; "
          f"max D'/bound = {worst2:.4f}; violations of the ORIGINAL display D(theta) = D'(2 theta): {viol_orig}")

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; low = x & -x
            rows = [y ^ x if y & low else y for y in rows]
    return r

def par():
    for n, K in ((6, ()), (7, (6,)), (8, (6, 7))):
        v = 0
        others = [u for u in range(1, n) if u not in K]; m = len(others)
        idx = {u: i for i, u in enumerate(others)}
        # bound: E over X' on the m free-star neighbours
        xp = list(combinations(others, 2)); tot = 0.0
        for bits in range(1 << len(xp)):
            rows = [0] * m
            for i, (a, b) in enumerate(xp):
                if bits >> i & 1:
                    rows[idx[a]] |= 1 << idx[b]; rows[idx[b]] |= 1 << idx[a]
            tot += 2.0 ** (-rank2(rows) / 2)
        bound = tot / (1 << len(xp))
        for seed in (1, 2, 3):
            rnd = random.Random(seed)
            pairs, fixed, free, tri = setup(n, K, v, seed, 0.5)
            nov = [e for e in free if v not in e]
            table = {}
            s_ok = 0; s_ctl = 0
            for bits in product((0, 1), repeat=len(free)):
                adj = dict(fixed); adj.update(zip(free, bits))
                key = tuple(adj[e] for e in nov)
                if key not in table: table[key] = rnd.randint(0, 1)   # arbitrary function of pairs off v
                T = tcount(adj, tri)
                s_ok += (-1) ** (T + table[key])
                s_ctl += (-1) ** (T + T)                               # L = T (depends on the star): not allowed
            bias = abs(s_ok) / 2 ** len(free)
            print(f"par: n={n} |K|={len(K)} m={m} seed={seed}: |E(-1)^(T+L)| = {bias:.6f} <= E 2^(-rank/2) = {bound:.6f} "
                  f"(2^(m/2) bound = {bound * 2 ** (m / 2):.4f}): {'OK' if bias <= bound + 1e-12 else 'VIOLATION'}; "
                  f"control L = T: {abs(s_ctl) / 2 ** len(free):.1f}", flush=True)

if __name__ == "__main__":
    {"dec": dec, "par": par}[sys.argv[1]]()
