"""Round 1578 (2): exact check of the top-degree identification for the 5-clique parity.
Free variables: cross edges L x R; fixed: edges inside L (G_L) and inside R (G_R).
Claim: the coefficient of z_e z_f (e = ac, f = bd; a, b in L; c, d in R; a != b, c != d)
in D_h1 D_h2 D_h3 D_h4 P equals
  G_L[a,b] G_R[c,d] ( sum_{g in R - {c,d}} G_R[c,g] G_R[d,g] Perm(ad, ag, bc, bg)
                    + sum_{x in L - {a,b}} G_L[a,x] G_L[b,x] Perm(ad, bc, xc, xd) ),
Perm(e1..e4) = sum over bijections sigma of prod_i h_sigma(i)(e_i)."""
import random, itertools
rng = random.Random(15782)
bad = 0; n = 0
for trial in range(25):
    nL, nR = 4, 4 + trial % 2
    L = list(range(nL)); Rv = list(range(nL, nL + nR)); V = L + Rv
    G = {}
    for u, v in itertools.combinations(V, 2):
        if (u in L) == (v in L):
            G[(u, v)] = rng.random() < 0.6
    cross = [(a, c) for a in L for c in Rv]
    idx = {e: i for i, e in enumerate(cross)}
    def edge(u, v, z):
        if u > v: u, v = v, u
        if (u in L) != (v in L):
            return (z >> idx[(u, v)]) & 1
        return 1 if G[(u, v)] else 0
    fives = list(itertools.combinations(V, 5))
    def P(z):
        s = 0
        for f5 in fives:
            prod = 1
            for u, v in itertools.combinations(f5, 2):
                if not edge(u, v, z): prod = 0; break
            s ^= prod
        return s
    hs = [rng.randrange(1 << len(cross)) for _ in range(4)]
    def Q(z):
        s = 0
        for T in range(16):
            w = z
            for i in range(4):
                if T >> i & 1: w ^= hs[i]
            s ^= P(w)
        return s
    def hb(i, u, v):
        if u > v: u, v = v, u
        return (hs[i] >> idx[(u, v)]) & 1
    def perm(es):
        s = 0
        for sg in itertools.permutations(range(4)):
            prod = 1
            for k in range(4):
                prod &= hb(sg[k], *es[k])
            s ^= prod
        return s
    def g(u, v):
        if u > v: u, v = v, u
        return 1 if G[(u, v)] else 0
    for _ in range(4):
        a, b = rng.sample(L, 2); c, d = rng.sample(Rv, 2)
        e = 1 << idx[(a, c)]; f = 1 << idx[(b, d)]
        coef = Q(e ^ f) ^ Q(e) ^ Q(f) ^ Q(0)
        tot = 0
        for gg in Rv:
            if gg in (c, d): continue
            tot ^= g(c, gg) & g(d, gg) & perm([(a, d), (a, gg), (b, c), (b, gg)])
        for x in L:
            if x in (a, b): continue
            tot ^= g(a, x) & g(b, x) & perm([(a, d), (b, c), (x, c), (x, d)])
        want = g(a, b) & g(c, d) & tot
        n += 1
        if coef != want:
            bad += 1
print('5-clique top-degree identification: %d coefficients, failures %d' % (n, bad))
