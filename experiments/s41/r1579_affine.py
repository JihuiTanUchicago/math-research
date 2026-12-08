"""Round 1579: F5 (FIVE-FLAT, R621) as an affine function of h1 given h2, h3, h4.
(1) exact check of AFFINE-EXP-MOMENT on small random affine families F = F0 + sum u_e W_e
    (independent uniform u_e): E_u 2^(-rank F) = E_(x,y) (-1)^(x^T F0 y) 1[x^T W_e y = 0 all e];
(2) for F5 with parts A, B (L) and C, D, E (R; apex g in R - {c,d}, x in L - {a,b}), compute the
    support of W_ad = coefficient matrix of h1(ad) and the fraction of it lying outside block (a,d)
    (leakage through apex g in D or C and through x-terms)."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
rng = random.Random(1579)
def par(x): return bin(x).count('1') & 1
bad = 0; n = 0
for _ in range(40):
    r = rng.randint(2, 4); c = rng.randint(2, 4); k = rng.randint(1, 4)
    F0 = [rng.randrange(1 << c) for _ in range(r)]
    W = [[rng.randrange(1 << c) if rng.random() < 0.6 else 0 for _ in range(r)] for _ in range(k)]
    lhs = 0.0
    for u in range(1 << k):
        M = list(F0)
        for e in range(k):
            if u >> e & 1: M = [a ^ b for a, b in zip(M, W[e])]
        lhs += 2.0 ** (-rank_big(M))
    lhs /= 2 ** k
    rhs = 0.0
    for x in range(1 << r):
        xF0 = 0; xW = [0] * k
        for i in range(r):
            if x >> i & 1:
                xF0 ^= F0[i]
                for e in range(k): xW[e] ^= W[e][i]
        for y in range(1 << c):
            if all(par(v & y) == 0 for v in xW):
                rhs += -1.0 if par(xF0 & y) else 1.0
    rhs /= 2 ** (r + c)
    n += 1
    if abs(lhs - rhs) > 1e-9: bad += 1
print('(1) AFFINE-EXP-MOMENT: %d instances, failures %d' % (n, bad))

# (2) leakage of h1(ad)
m = 4; p = 0.5
A = ['a%d' % i for i in range(m)]; B = ['b%d' % i for i in range(m)]
C = ['c%d' % i for i in range(m)]; D = ['d%d' % i for i in range(m)]; E = ['e%d' % i for i in range(m)]
L = A + B; R = C + D + E
G = {}
def g(u, v):
    key = tuple(sorted((u, v)))
    if key not in G: G[key] = rng.random() < p
    return G[key]
h = [{}, {}, {}, {}]
def hb(i, u, v):
    key = (u, v) if u in L else (v, u)
    if key not in h[i]: h[i][key] = rng.random() < 0.5
    return h[i][key]
def pi3(es):  # sum over bijections of 3 edges onto h2, h3, h4
    s = 0
    for sg in itertools.permutations((1, 2, 3)):
        prod = 1
        for k_, e in zip(sg, es): prod &= hb(k_, *e)
        s ^= prod
    return s
inside = 0; outside = 0; crossviol = []
for a in A:
    for d in D:
        for a2 in A:
            for c2 in C:
                for b2 in B:
                    for d2 in D:
                        if not (g(a2, b2) and g(c2, d2)): continue
                        coef = 0
                        # g-terms: Perm(a2 d2, a2 gg, b2 c2, b2 gg); h1 on edge (a,d)
                        for gg in R:
                            if gg in (c2, d2) or not (g(c2, gg) and g(d2, gg)): continue
                            es = [(a2, d2), (a2, gg), (b2, c2), (b2, gg)]
                            for i_, e in enumerate(es):
                                if e == (a, d):
                                    coef ^= pi3([es[j] for j in range(4) if j != i_])
                        for xx in L:
                            if xx in (a2, b2) or not (g(a2, xx) and g(b2, xx)): continue
                            es = [(a2, d2), (b2, c2), (xx, c2), (xx, d2)]
                            for i_, e in enumerate(es):
                                if e == (a, d):
                                    coef ^= pi3([es[j] for j in range(4) if j != i_])
                        if coef:
                            if a2 == a and d2 == d: inside += 1
                            else: outside += 1
                            if a2 != a and d2 != d: crossviol.append((a, d, a2, d2))
print('(2) support of W_ad over all (a,d), m = 4: inside block %d, outside block %d (leakage fraction %.2f)' % (inside, outside, outside / max(1, inside + outside)))
print('(3) CROSS-SUPPORT: entries outside row block a and column block d: %d' % len(crossviol))
