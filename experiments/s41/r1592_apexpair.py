"""Round 1592: R634 check (apex-pair bits for the 6-clique flattening).
L = {a, b} u A2, R = {c, d} u E.  Toggling h1(x0 g0) (x0 in A2, g0 in E) changes the coefficient of
z_ac z_bd in D_h1..D_h7 P by
  G_L[a,b] G_R[c,d] G_L[a,x0] G_L[b,x0] G_R[c,g0] G_R[d,g0] * minor,
minor = det over F2 of [h_j(e_i)] with i over (ad, ag0, bc, bg0, x0 c, x0 d) and j over h2..h7
(cofactor of the entry h1(x0 g0)).  Verified by finite differences of the full 6-clique parity."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1591_six import det2
rng = random.Random(1592)
bad = 0; n = 0
for trial in range(5):
    a, b, x0, x1 = 0, 1, 2, 3; c, d, g0, g1 = 4, 5, 6, 7
    L = [a, b, x0, x1]; R = [c, d, g0, g1]; V = L + R
    G = {}
    for u, v in itertools.combinations(V, 2):
        if (u in L) == (v in L): G[(u, v)] = rng.random() < 0.75
    cross = [(u, v) for u in L for v in R]; idx = {e: i for i, e in enumerate(cross)}
    def g(u, v):
        if u > v: u, v = v, u
        return 1 if G[(u, v)] else 0
    def ed(u, v, z):
        if u > v: u, v = v, u
        if (u in L) != (v in L): return (z >> idx[(u, v)]) & 1
        return 1 if G[(u, v)] else 0
    sixes = list(itertools.combinations(V, 6))
    def P(z):
        s = 0
        for f in sixes:
            pr = 1
            for u, v in itertools.combinations(f, 2):
                if not ed(u, v, z): pr = 0; break
            s ^= pr
        return s
    hs = [rng.randrange(1 << len(cross)) for _ in range(7)]
    def coef():
        def Q(z):
            s = 0
            for T in range(128):
                w = z
                for i in range(7):
                    if T >> i & 1: w ^= hs[i]
                s ^= P(w)
            return s
        e = 1 << idx[(a, c)]; f = 1 << idx[(b, d)]
        return Q(e ^ f) ^ Q(e) ^ Q(f) ^ Q(0)
    def hb(i, u, v):
        if u > v: u, v = v, u
        return (hs[i] >> idx[(u, v)]) & 1
    for (xx, gg) in ((x0, g0), (x1, g1), (x0, g1)):
        k0 = coef()
        hs[0] ^= 1 << idx[(xx, gg)]
        k1 = coef()
        hs[0] ^= 1 << idx[(xx, gg)]
        es = [(a, d), (a, gg), (b, c), (b, gg), (xx, c), (xx, d)]
        rows = [sum(hb(j, *es[i]) << (j - 1) for j in range(1, 7)) for i in range(6)]
        want = g(a, b) & g(c, d) & g(a, xx) & g(b, xx) & g(c, gg) & g(d, gg) & det2(rows, 6)
        n += 1
        if (k0 ^ k1) != want: bad += 1
    # an edge outside A2 x E, e.g. a d, must NOT be confined to one apex pair (sanity)
print('R634 apex-pair coefficient: %d toggles, failures %d' % (n, bad))
