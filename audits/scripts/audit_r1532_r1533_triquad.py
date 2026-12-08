#!/usr/bin/env python3
"""Audit run 120: Sections 397, 398 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R575 TRI-QUAD, R576 DET-ENTRY / K4-SPARSE).
Standard library only.  python3 audits/scripts/audit_r1532_r1533_triquad.py   (about 20 s)
Y1 block structure of 397.2 (own construction of M_h[S',S'] for planted triangle parity)
Y2 RANDOM-RANK 397.3 by exact enumeration of all r x c matrices
Y3 numbers of 397.4, 397.5 (constants, table, crossover with TRI-GROUP)
Y4 DET-ENTRY 398.1 against brute-force iterated derivatives
Y5 K4-SPARSE 398.2 at n = 30 (order of magnitude)
Y6 C1420 planted form: rank 0 when n - k <= 1 (triangle parity)
"""
import random, math, itertools
from itertools import combinations
p = math.exp(-2)

def rank_rows(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r

def E(a, b): return (a, b) if a < b else (b, a)

# ---------------- Y1
def y1(trials=200, seed=1):
    rnd = random.Random(seed); bad = 0; strict = 0; tot = 0
    for _ in range(trials):
        n = rnd.randint(9, 15); k = rnd.randint(0, 4)
        K = set(rnd.sample(range(n), k)); rest = [v for v in range(n) if v not in K]
        rnd.shuffle(rest); w = len(rest) // 3
        A, B1, B2 = rest[:w], rest[w:2*w], rest[2*w:3*w]
        q = 0.45  # larger density than e^-2 so that the small blocks are non trivial; p <= 1/2 is all the proof uses
        st = {}
        for e in combinations(range(n), 2):
            if e[0] in K and e[1] in K: st[e] = 'K'; continue
            u = rnd.random(); st[e] = 'h' if u < q else ('s' if u < 2*q else 'o')
        S1 = [e for e in st if st[e] in 'hs']; idx = {e: i for i, e in enumerate(S1)}
        # full matrix: cubic part of t_K restricted to S' = triangles with all three edges in S'
        rows = [0] * len(S1)
        for a, b, c in combinations(range(n), 3):
            es = [E(a, b), E(a, c), E(b, c)]
            if all(e in idx for e in es):
                for i in range(3):
                    g = es[i]; e, f = es[(i+1) % 3], es[(i+2) % 3]
                    if st[g] == 'h':
                        rows[idx[e]] ^= 1 << idx[f]; rows[idx[f]] ^= 1 << idx[e]
        full = rank_rows(rows)
        # claimed submatrix
        rsel = [E(v, a) for v in A for a in B1 if st[E(v, a)] == 'h']
        csel = [E(a, c) for a in B1 for c in B2 if st[E(a, c)] in 'hs']
        cm = sum(1 << idx[f] for f in csel)
        # entrywise comparison with the block diagonal description
        for (v, a) in [(v, a) for v in A for a in B1 if st[E(v, a)] == 'h']:
            row = rows[idx[E(v, a)]]
            for a2 in B1:
                for c in B2:
                    f = E(a2, c)
                    if f in idx:
                        ent = (row >> idx[f]) & 1
                        want = 1 if (a2 == a and st[E(v, c)] == 'h') else 0
                        if ent != want: bad += 1
        blocksum = 0
        for a in B1:
            Ra = [v for v in A if st[E(v, a)] == 'h']; La = [c for c in B2 if st[E(a, c)] in 'hs']
            blocksum += rank_rows([sum(1 << j for j, c in enumerate(La) if st[E(v, c)] == 'h') for v in Ra])
        sub = rank_rows([rows[idx[e]] & cm for e in rsel])
        if sub != blocksum or full < blocksum: bad += 1
        strict += full > blocksum; tot += 1
    print("Y1 block structure: violations", bad, "of", tot, "samples; rank M[S',S'] > sum of block ranks in", strict)

# ---------------- Y2
def y2():
    worst = 0.0
    for (r, c) in [(2, 3), (3, 4), (3, 5), (4, 4)]:
        for pp in (0.5, 0.3, p):
            dist = [0.0] * (min(r, c) + 1)
            for bits in range(1 << (r * c)):
                rows = [(bits >> (i * c)) & ((1 << c) - 1) for i in range(r)]
                wt = bin(bits).count('1')
                dist[rank_rows(rows)] += pp**wt * (1 - pp)**(r * c - wt)
            for t in range(0, r + 1):
                lhs = sum(dist[:t]); rhs = 2**r * (1 - pp)**((c - t) * (r - t))
                # sharper form actually proved: C(r,t) (1-p)^((c-t+1)(r-t)) for t >= 1 (dim W <= t - 1)
                worst = max(worst, lhs / rhs)
                assert lhs <= rhs * (1 + 1e-12), (r, c, pp, t, lhs, rhs)
    print("Y2 RANDOM-RANK exact: all cases hold, max ratio lhs/rhs = %.4f" % worst)

# ---------------- Y3
def lnbound(w, gamma=0.01):
    r = math.ceil(p * w / 2); c = math.ceil(p * w); t = r // 2
    a = gamma * w + r * math.log(2) - (c - t) * (r - t) * math.log(1 / (1 - p))
    b = w * math.log(math.exp(-p * w / 8) + math.exp(-p * w / 4) + math.exp(-gamma * w) + 2**(-t / 2))
    m = max(a, b); return m + math.log(math.exp(a - m) + math.exp(b - m)), a, b
def y3():
    c1 = 3 * p * p / 16 * math.log(1 / (1 - p))
    print("Y3 constant (3p^2/16) ln(1/(1-p)) = %.6f ; /18 = %.3e" % (c1, c1 / 18))
    phi5 = 0.923893438640
    for nk in (600, 1000, 2000, 3000, 5000):
        w = nk // 3; L, a, b = lnbound(w)
        print("   n-k=%5d w=%4d ln E-bound=%8.1f (term1 %.1f, term2 %.1f) ln adv=%8.1f  TRI-GROUP %.1f" % (nk, w, L, a, b, L / 2, (nk // 5) / 2 * math.log(phi5)))
    first = None
    for nk in range(300, 800):
        if lnbound(nk // 3)[0] / 2 < (nk // 5) / 2 * math.log(phi5):
            first = nk; break
    last_fail = max(nk for nk in range(300, 2000) if not lnbound(nk // 3)[0] / 2 < (nk // 5) / 2 * math.log(phi5))
    fails = [nk for nk in range(first, last_fail + 1) if not lnbound(nk // 3)[0] / 2 < (nk // 5) / 2 * math.log(phi5)]
    print("   first n-k where TRI-QUAD < TRI-GROUP:", first, "; last n-k where it is not:", last_fail, "; number of failures in between:", len(fails))
    print("   failures >= 560:", [nk for nk in fails if nk >= 560])
    # best gamma
    for nk in (600, 1000):
        best = min((lnbound(nk // 3, g / 1000)[0], g / 1000) for g in range(1, 200))
        print("   n-k=%d best gamma %.3f ln E-bound %.1f" % (nk, best[1], best[0]))

# ---------------- Y4
def deriv(P, h):
    out = set()
    for C in P:
        on = [g for g in C if g in h]
        for m in range(1, len(on) + 1):
            for T in combinations(on, m):
                out ^= {C - frozenset(T)}
    return out
def det2(Mx):
    return rank_rows([sum(b << j for j, b in enumerate(row)) for row in Mx]) == len(Mx)
def y4(trials=300, seed=2):
    rnd = random.Random(seed); bad = 0
    for _ in range(trials):
        N = rnd.randint(6, 8); d = rnd.choice((3, 4, 5))
        P = {frozenset(C) for C in combinations(range(N), d) if rnd.random() < 0.5}
        # lower degree terms must not matter
        Plow = {frozenset(C) for dd in range(0, d) for C in combinations(range(N), dd) if rnd.random() < 0.3}
        hs = [{g for g in range(N) if rnd.random() < 0.5} for _ in range(d - 2)]
        Q = P | Plow
        for h in hs: Q = deriv(Q, h)
        quad = {C for C in Q if len(C) == 2}
        assert all(len(C) <= 2 for C in Q)
        pred = set()
        for e, f in combinations(range(N), 2):
            s = 0
            for C in P:
                if e in C and f in C:
                    rest = sorted(C - {e, f})
                    s ^= det2([[1 if g in h else 0 for h in hs] for g in rest]) if rest else 1
            if s: pred.add(frozenset((e, f)))
        bad += quad != pred
    print("Y4 DET-ENTRY: mismatches", bad, "of", trials)

# ---------------- Y5
def y5(n=30, samples=20, seed=3):
    rnd = random.Random(seed); ranks = []; sizes = []; ncl = []
    edges = list(combinations(range(n), 2))
    for _ in range(samples):
        S = {e for e in edges if rnd.random() < 2 * p}; idx = {e: i for i, e in enumerate(sorted(S))}
        hs = [{e for e in S if rnd.random() < 0.5} for _ in range(4)]
        rows = [0] * len(S); cnt = 0
        for Q in combinations(range(n), 4):
            es = [E(a, b) for a, b in combinations(Q, 2)]
            if all(e in S for e in es):
                cnt += 1
                for e, f in combinations(es, 2):
                    rest = [g for g in es if g != e and g != f]
                    if det2([[1 if g in h else 0 for h in hs] for g in rest]):
                        rows[idx[e]] ^= 1 << idx[f]; rows[idx[f]] ^= 1 << idx[e]
        ranks.append(rank_rows(rows)); sizes.append(len(S)); ncl.append(cnt)
    m = sum(ranks) / samples
    lnE = math.log(sum(2**(-r / 2) for r in ranks) / samples)
    print("Y5 K4-SPARSE n=%d: mean |S| %.0f, mean cliques %.1f, mean rank %.1f, ranks %s, ln E %.2f" % (n, sum(sizes) / samples, sum(ncl) / samples, m, sorted(ranks), lnE))
    print("   expected number of cliques (2p)^6 C(n,4) = %.1f" % ((2 * p)**6 * math.comb(n, 4)))

def y6():
    # n - k = 1: S' is inside the star of the outside vertex; no triangle has its three edges off E(K)
    n = 8; K = set(range(7)); cnt = 0
    for a, b, c in combinations(range(n), 3):
        es = [E(a, b), E(a, c), E(b, c)]
        if not any(e[0] in K and e[1] in K for e in es): cnt += 1
    print("Y6 triangles of K_8 with no edge inside a 7-clique K:", cnt, "(so M = 0, functional = 1, for every n when k = n - 1)")

if __name__ == "__main__":
    y1(); y2(); y3(); y4(); y5(); y6()
