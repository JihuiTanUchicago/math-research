#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION_CHATGPT.md.
T1 Section 2: exact binomial tail <= (sqrt(15)/8)^l and 2^m * tail < 1 for l = smallest odd >= m; constants of the
   greedy step and of T = 64(L+1); the greedy elimination run on toy version spaces.
T2 Section 3: constants of the agreement test (1/16, 1/20, 1/32); unanimous version space as counterexample to the
   'disagree' predicate; strong-majority lists found by sampling on toy version spaces.
T3 Section 4: sparse synthesis circuit built gate by gate, evaluated, gate count against the bound;
   exact hypergeometric tail against binom(d,h)(q/N)^h and 4^-h; counting exponents."""
import random, itertools
from fractions import Fraction as F
from math import comb, log2, ceil, floor, e as E, sqrt
random.seed(33)

# ---- T1
for m in range(1, 400):
    l = m if m % 2 else m + 1
    p = F(1, 16)
    tail = sum(comb(l, i) * p ** i * (1 - p) ** (l - i) for i in range((l + 1) // 2, l + 1))
    assert float(tail) <= (sqrt(15) / 8) ** l and 2 ** m * tail < 1
assert F(101, 99) * F(15, 16) <= F(31, 32) and F(31, 32) ** 64 < F(1, 2)
print('T1 Chernoff: exact tail of Bin(l, 1/16) at l/2 <= (sqrt(15)/8)^l and N * tail < 1 for m < 400; (1.01/.99)(15/16) <= 31/32; (31/32)^64 < 1/2')
# toy greedy: class = all functions with <= w ones on m bits (a stand-in for 'size <= s'), target f outside with margin
runs = 0
for _ in range(200):
    m = 4; N = 16
    V = [tuple(random.randrange(2) for _ in range(N)) for _ in range(random.randrange(1, 40))]
    f = tuple(random.randrange(2) for _ in range(N))
    # hypothesis of the lemma fails only if some majority of l members of V equals f; here test the dichotomy directly:
    best = max(F(sum(c[x] != f[x] for c in V), len(V)) for x in range(N))
    if best < F(1, 16):
        maj = tuple(int(2 * sum(c[x] for c in V) > len(V)) for x in range(N)); assert maj == f
    # greedy elimination terminates with an anti-checker iff f not in V
    S = list(V); addrs = []
    while S:
        x = min(range(N), key=lambda y: sum(c[y] == f[y] for c in S))
        S2 = [c for c in S if c[x] == f[x]]
        if len(S2) == len(S): break
        S = S2; addrs.append(x)
    assert (not S) == (f not in V); runs += 1
print('   toy version spaces: dichotomy of the lemma and greedy anti-checker on %d random instances' % runs)

# ---- T2
assert F(99, 101) / 16 > F(1, 20) and F(99, 101) / 20 > F(1, 32)
# unanimous version space: every member agrees with H everywhere, so 'disagree with H >= 1/20' fails for every list
V = [(0, 1, 1, 0)] * 7; H = V[0]
assert all(sum(c[x] != H[x] for c in V) == 0 for x in range(4))
ok = 0
for _ in range(100):
    N = 32; m = 5; l = 5
    base = [random.randrange(2) for _ in range(N)]
    V = [tuple(b ^ (random.random() < 0.03) for b in base) for _ in range(60)]
    strong = {x: b for x in range(N) for b in (0, 1) if F(sum(c[x] != b for c in V), len(V)) < F(1, 16)}
    found = False
    for _ in range(200):
        lst = [random.choice(V) for _ in range(l)]
        Hm = [int(sum(c[x] for c in lst) > l // 2) for x in range(N)]
        if all(Hm[x] == b for x, b in strong.items()):
            # then agreement with H is >= 1/16 at every address
            assert all(F(sum(c[x] == Hm[x] for c in V), len(V)) >= F(1, 16) for x in range(N)); found = True; break
    ok += found
assert ok == 100
print('T2 agreement test: (.99/1.01)/16 > 1/20, (.99/1.01)/20 > 1/32; unanimous space refutes the old predicate; strong-majority lists found on 100 toy spaces, agreement >= 1/16 everywhere')

# ---- T3 sparse synthesis
def build(m, supp):
    h = max(len(supp), 2); w = floor(log2(h)); assert w <= m
    blocks = [list(range(i, min(i + w, m))) for i in range(0, m, w)]
    gates = m                                            # complements of the inputs
    ind = []                                             # ind[blk][pattern] evaluated lazily; count prefix-tree gates
    for B in blocks:
        g = 0
        for i in range(2, len(B) + 1): g += 2 ** i       # level i: AND of a level i-1 indicator with a literal
        gates += g; ind.append(B)
    terms = len(supp)
    gates += terms * (len(blocks) - 1) + max(terms - 1, 0)
    def ev(a):
        return int(any(all(all(((a >> i) & 1) == ((p >> i) & 1) for i in B) for B in blocks) for p in supp))
    return gates, ev, len(blocks), w
worst = 0
for _ in range(300):
    m = random.randrange(2, 11); h = random.randrange(2, min(2 ** m, 40) + 1)
    supp = random.sample(range(2 ** m), random.randrange(0, h + 1))
    gates, ev, b, w = build(m, supp)
    assert all(ev(a) == (a in supp) for a in range(2 ** m))
    bound = m + 4 * h * b + h * b                         # m + (2^(w+1) <= 2h per block ... generous) + terms
    assert gates <= bound and b <= m / w + 1
    worst = max(worst, gates / (m + h * (1 + m / log2(h))))
print('T3 sparse synthesis: 300 random supports (m <= 10): function correct, gates <= m + 5hb; max gates/(m + h(1 + m/log h)) = %.2f' % worst)
def hyper_tail(N, q, d, h):
    return sum(F(comb(q, i) * comb(N - q, d - i), comb(N, d)) for i in range(h, min(q, d) + 1))
cnt = 0
for _ in range(400):
    N = random.randrange(20, 400); d = random.randrange(1, N // 2); h = random.randrange(1, d + 1); q = random.randrange(0, N + 1)
    t = hyper_tail(N, q, d, h); b1 = comb(d, h) * F(q, N) ** h
    assert t <= b1 and float(b1) <= (E * d * q / (h * N)) ** h * (1 + 1e-9)
    if q <= floor(h * N / (4 * E * d)): assert t <= F(1, 4) ** h; cnt += 1
print('   hypergeometric tail <= binom(d,h)(q/N)^h <= (e d q/(hN))^h on 400 random parameters; <= 4^-h in the %d cases with q <= hN/(4ed)' % cnt)
for beta in (0.1, 0.3, 0.49):
    for m in (200, 2000, 20000):
        S = 2.0 ** (beta * m) if beta * m < 1000 else None
        lgS = beta * m
        circ = (lgS + 1) + log2(m + 2) + lgS + 1 + (2 ** 0) * 0     # prefactor, negligible
        per_gate = 4 + 2 * (lgS + 1)                               # log2 of 16 (m+S+2)^2, with m+S+2 <= 2S
        lg_choices_per_S = 16 * (m - lgS - 5)                      # d = ceil(16 S) <= 32 S
        assert lg_choices_per_S - per_gate > m                     # difference Omega(S m)
print('   counting: 16 (m - beta m - 5) - (2 beta m + 6) > m for beta in (0.1, 0.3, 0.49), m >= 200')
print('all tests passed')
