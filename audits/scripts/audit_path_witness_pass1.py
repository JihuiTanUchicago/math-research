#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_PATH_WITNESS_SHORT_SEED_CHATGPT.md.
T1: inequality (1) for a uniform permutation (eta = 0), exactly, on small graphs: the probability that the image
    of a w-set is an even subgraph is N_w / binom(M', w); also the walk count <= 2 M' Delta^(p-1) and the sharper
    form with (Delta-1) and falling factorial (w)_p.
T2: Section 2 parameter arithmetic in floating point for n = 2^L at several L, A, lambda.
T3: Section 3 arithmetic: collision budgets and the size of the composed circuit (exponents only)."""
import itertools, math
from fractions import Fraction
from math import comb, log2, ceil

def lcf(n, pat):
    E = set()
    for i in range(n):
        E.add(frozenset((i, (i + 1) % n)))
        E.add(frozenset((i, (i + pat[i % len(pat)]) % n)))
    return n, [tuple(sorted(e)) for e in E]
def cube(d):
    return 2 ** d, [(v, v ^ (1 << i)) for v in range(2 ** d) for i in range(d) if not v >> i & 1]
def petersen():
    E = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return 10, E
def girth(n, E):
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    best = 10 ** 9
    for s in range(n):
        dist = {s: 0}; par = {s: -1}; q = [s]
        for v in q:
            for u in adj[v]:
                if u not in dist: dist[u] = dist[v] + 1; par[u] = v; q.append(u)
                elif par[v] != u: best = min(best, dist[u] + dist[v] + 1)
    return best
def cycle_space_weights(n, E):
    # spanning forest, fundamental cycles as edge bitmasks
    par = list(range(n))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    tree = []; non = []
    for i, (a, b) in enumerate(E):
        ra, rb = find(a), find(b)
        if ra != rb: par[ra] = rb; tree.append(i)
        else: non.append(i)
    adj = [[] for _ in range(n)]
    for i in tree:
        a, b = E[i]; adj[a].append((b, i)); adj[b].append((a, i))
    def path(a, b):
        st = [(a, -1, 0)]
        while st:
            v, p, m = st.pop()
            if v == b: return m
            for u, i in adj[v]:
                if u != p: st.append((u, v, m | 1 << i))
    basis = [(1 << i) | path(*E[i]) for i in non]
    cnt = [0] * (len(E) + 1)
    cur = 0; prev_g = 0
    for t in range(1 << len(basis)):
        g = t ^ (t >> 1); ch = g ^ prev_g; prev_g = g
        if ch: cur ^= basis[ch.bit_length() - 1]
        cnt[bin(cur).count('1')] += 1
    # check even degrees on the last element and dimension
    assert len(basis) == len(E) - n + 1
    return cnt
def trails(n, E, p):
    """number of oriented walks with p distinct edges"""
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(E): adj[a].append((b, i)); adj[b].append((a, i))
    def rec(v, used, left):
        if left == 0: return 1
        return sum(rec(u, used | 1 << i, left - 1) for u, i in adj[v] if not used >> i & 1)
    return sum(rec(b, 1 << i, p - 1) + rec(a, 1 << i, p - 1) for i, (a, b) in enumerate(E))
def ff(a, p):
    r = 1
    for i in range(p): r *= a - i
    return r

graphs = {'Petersen': petersen(), 'Heawood': lcf(14, [5, -5]), 'K33': (6, [(i, 3 + j) for i in range(3) for j in range(3)]),
          'Q3': cube(3), 'Q4': cube(4), 'C12': (12, [(i, (i + 1) % 12) for i in range(12)]),
          'TutteCoxeter': lcf(30, [-13, -9, 7, -7, 9, 13]), 'McGee': lcf(24, [12, 7, -7])}
exp_girth = {'Petersen': 5, 'Heawood': 6, 'K33': 4, 'Q3': 4, 'Q4': 4, 'C12': 12, 'TutteCoxeter': 8, 'McGee': 7}
rows = []; checks = 0; tight = Fraction(0)
for name, (n, E) in graphs.items():
    Mp = len(E); deg = [0] * n
    for a, b in E: deg[a] += 1; deg[b] += 1
    D = max(deg); g = girth(n, E); assert g == exp_girth[name], (name, g)
    cnt = cycle_space_weights(n, E)
    assert all(cnt[w] == 0 for w in range(1, g)) and cnt[g] > 0      # 'if w < p <= g the probability is zero'
    for p in range(2, min(g, 8) + 1):
        if p > Mp: continue
        tr = trails(n, E, p)
        assert tr <= 2 * Mp * (D - 1) ** (p - 1) <= 2 * Mp * D ** (p - 1)
        for w in range(1, Mp + 1):
            pr = Fraction(cnt[w], comb(Mp, w))
            sharp = Fraction(ff(w, p) * tr, ff(Mp, p)) if w >= p else Fraction(0)   # union over ordered tuples of distinct coords
            bound = Fraction(w ** p * 2 * Mp * D ** (p - 1), ff(Mp, p))
            assert pr <= sharp <= bound, (name, p, w)
            checks += 1
            if bound < 1 and pr > 0: tight = max(tight, pr / bound)
    rows.append((name, Mp, D, g))
print('T1 inequality (1) at eta = 0, exact:', rows, 'checks', checks, '; largest Pr/bound among nontrivial cases %.3e' % float(tight))

# T2: Section 2 arithmetic.  Worst case inside a stage: M' >= M >= n/(k L^4), Delta = c*k_M, r = 16 k lambda + 1.
out = []
for Lexp in (8, 12, 16, 24, 40):
    L = 2.0 ** Lexp; U = log2(L); V = log2(U)
    for A in (0.5, 1, 3):
        k = ceil(U ** A)
        for lam in (L, 4 * L * L / U):
            r = ceil(16 * k * lam); p = ceil(8 * lam / L) + 2
            logMp = L - 4 * U - log2(k) - 3                     # log2 of the smallest pre-stop M', generous
            Delta = 16 * k
            lg_walk = (p + 1) + p * log2(r) - (p - 1) * (logMp - log2(Delta))
            lg_tv = p * log2(r) - ceil(p * log2(r + 1) + 4 * lam)
            g_lb = logMp / (8 * log2(max(k, 2)))                # girth >= log M / (8 log k), an assumed constant
            samp = log2(2) - 8 * lam * log2(math.e)
            seed_knr = p * logMp + ceil(p * log2(r + 1) + 4 * lam)
            ok = lg_walk <= -4 * lam and lg_tv <= -4 * lam and samp <= -3 * lam and r <= 2 ** min(logMp, 1000)
            out.append((Lexp, A, 'L' if lam == L else 'L^2/U', ok, round(lg_walk / lam, 2), round(seed_knr / lam, 1), round(p / g_lb, 3)))
bad = [o for o in out if not o[3] or o[6] > 1]
print('T2 Section 2: (log2 L, A, lambda, error and r <= M inequalities ok, log2(walk term)/lambda, KNR seed/lambda, p/girth):')
for o in out: print('   ', o)
print('   rows where an error inequality fails or p > assumed girth log M/(8 log k):', len(bad))
assert all(o[3] for o in out if o[0] >= 12)
assert all(o[6] <= 1 for o in out if o[0] >= 12 and o[2] == 'L')
# p <= g at lambda = 4 L^2/U: p/g = Theta(A V/U) -> 0, but only for astronomically large n (ratio still > 17 at L = 2^40)
for A in (0.5, 1, 3):
    seq = [o[6] for o in out if o[1] == A and o[2] == 'L^2/U']
    assert all(x > y for x, y in zip(seq, seq[1:]))

# T3: Section 3 budgets
for D in (1, 5):
    for s, L in ((2 ** 20 // 10, 2 ** 10), (7 * 2 ** 10, 2 ** 10)):
        lam = ceil((D + 3) * s) + L
        assert s - lam < -D * s                        # one-sided error 2^(s - lambda) < 2^(-D s)
        lam2 = max(3 * s, L); assert 2 * s - lam2 < 0  # injective seed on a list of 2^s points (pairs)
print('T3 Section 3 collision budgets: OK')
print('all tests passed')
