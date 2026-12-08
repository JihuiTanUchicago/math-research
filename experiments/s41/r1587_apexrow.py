"""Round 1587: APEX-ROW reduction for the 5-clique flattening (R629).
Submatrix of F5 (R621): rows (a, c), a in A1, c in C; columns (b, d2), b in B, d2 in D1.
Bits h1(ad) with a in A1, d in D2 (D = D1 u D2) occur only in row block a (through apex g = d).
(1) exact check of this support claim and of the coefficient formula
    coef of h1(ad) in entry (a c, b d2) = G_L[a,b] G_R[c,d2] G_R[c,d] G_R[d2,d] Pi3(a d2, b c, b d)
    (Pi3 = sum over bijections of the three edges onto h2, h3, h4), m small, by toggling h1(ad) in the
    full F5 formula (sum over all apices g in R and x in L);
(2) Monte Carlo of r_a = dim span{W_ad y : d in D2} for uniform y (the row statement C1461)."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
rng = random.Random(1587)
def setup(m, p):
    A1 = ['a%d' % i for i in range(m)]; B = ['b%d' % i for i in range(m)]
    C = ['c%d' % i for i in range(m)]; D1 = ['d%d' % i for i in range(m)]; D2 = ['e%d' % i for i in range(m)]
    L = A1 + B; R = C + D1 + D2
    G = {}; H = [{}, {}, {}, {}]
    def g(u, v):
        k = tuple(sorted((u, v)))
        if k not in G: G[k] = rng.random() < p
        return G[k]
    def hb(i, u, v):
        k = (u, v) if u in L else (v, u)
        if k not in H[i]: H[i][k] = rng.random() < 0.5
        return H[i][k]
    return A1, B, C, D1, D2, L, R, g, hb, H
def perm4(hb, es):
    s = 0
    for sg in itertools.permutations(range(4)):
        pr = 1
        for k, e in zip(sg, es): pr &= hb(k, *e)
        s ^= pr
    return s
def pi3(hb, es):
    s = 0
    for sg in itertools.permutations((1, 2, 3)):
        pr = 1
        for k, e in zip(sg, es): pr &= hb(k, *e)
        s ^= pr
    return s
def F5(entry, g, hb, L, R):
    a, c, b, d = entry
    if not (g(a, b) and g(c, d)): return 0
    s = 0
    for gg in R:
        if gg in (c, d): continue
        if g(c, gg) and g(d, gg): s ^= perm4(hb, [(a, d), (a, gg), (b, c), (b, gg)])
    for xx in L:
        if xx in (a, b): continue
        if g(a, xx) and g(b, xx): s ^= perm4(hb, [(a, d), (b, c), (xx, c), (xx, d)])
    return s
bad = 0; n = 0
for _ in range(6):
    m = 2
    A1, B, C, D1, D2, L, R, g, hb, H = setup(m, 0.6)
    for a in A1:
        for d in D2:
            for a2 in A1:
                for c in C:
                    for b in B:
                        for d2 in D1:
                            e = (a2, c, b, d2)
                            k = (a, d)
                            old = H[0].get(k, None)
                            H[0][k] = False; f0 = F5(e, g, hb, L, R)
                            H[0][k] = True; f1 = F5(e, g, hb, L, R)
                            if old is None: del H[0][k]
                            else: H[0][k] = old
                            coef = f0 ^ f1
                            want = 0
                            if a2 == a:
                                want = int(g(a, b) and g(c, d2) and g(c, d) and g(d2, d)) & pi3(hb, [(a, d2), (b, c), (b, d)])
                            n += 1
                            if coef != want: bad += 1
print('(1) APEX-ROW support and coefficient: %d checks, failures %d' % (n, bad))
for p in (0.5, 0.3):
    for m in (6, 8, 10):
        vals = []
        for _ in range(6):
            A1, B, C, D1, D2, L, R, g, hb, H = setup(m, p)
            a = A1[0]
            y = {(b, d2): rng.random() < 0.5 for b in B for d2 in D1}
            vecs = []
            for d in D2:
                v = 0
                for ci, c in enumerate(C):
                    if not g(c, d): continue
                    s = 0
                    for b in B:
                        if not g(a, b): continue
                        for d2 in D1:
                            if y[(b, d2)] and g(c, d2) and g(d2, d):
                                s ^= pi3(hb, [(a, d2), (b, c), (b, d)])
                    if s: v |= 1 << ci
                vecs.append(v)
            vals.append(rank_big(vecs))
        print('(2) p=%.1f m=%2d r_a = dim span{W_ad y : d in D2} (max m): %s' % (p, m, vals))
        sys.stdout.flush()
