"""Round 1595.
Part A (R637 check): the h1(x0 g0) coefficient of the z_ac z_bd flattening entry equals
G_L[a,x0] G_L[b,x0] * (rest), where rest does not depend on any edge of L x A2 (or R x E) other than
the masks; we toggle G_L[a,x0], G_L[b,x0], G_L[x0,x1], G_L[a,x1] and compare with the formula.
Part B (R638 check): Laplace linearization in the B x E row: K = sum_k h_k(bg) cof_k, cof_k free of h(bg).
Part C: arank of the apex tensor with the true cofactor K (h-bits with S-mask q = 1/2, graph p = 1/2)."""
import itertools, random, sys, math
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import arank_prob

def partA(seed):
    rng = random.Random(seed); bad = 0; n = 0
    a, b, x0, x1 = 0, 1, 2, 3; c, d, g0, g1 = 4, 5, 6, 7
    L = [a, b, x0, x1]; R = [c, d, g0, g1]; V = L + R
    G = {}
    for u, v in itertools.combinations(V, 2):
        if (u in L) == (v in L): G[(u, v)] = rng.random() < 0.8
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
    es = [(a, d), (a, g0), (b, c), (b, g0), (x0, c), (x0, d)]
    rows = [sum(hb(j, *es[i]) << (j - 1) for j in range(1, 7)) for i in range(6)]
    K = det2(rows, 6)
    for flips in ([], [(a, x0)], [(b, x0)], [(x0, x1)], [(a, x1)], [(a, x0), (x0, x1)]):
        for e in flips: G[e] = not G[e]
        k0 = coef(); hs[0] ^= 1 << idx[(x0, g0)]; k1 = coef(); hs[0] ^= 1 << idx[(x0, g0)]
        want = g(a, b) & g(c, d) & g(a, x0) & g(b, x0) & g(c, g0) & g(d, g0) & K
        n += 1; bad += (k0 ^ k1) != want
        for e in flips: G[e] = not G[e]
    return n, bad

def partB(seed):
    rng = random.Random(seed); bad = 0
    for _ in range(200):
        rows = [rng.randrange(64) for _ in range(6)]
        K = det2(rows, 6)
        # row 3 is h(bg); cof_k = det with row 3 replaced by unit vector e_k
        s = 0
        for k in range(6):
            r2 = list(rows); r2[3] = 1 << k
            s ^= (rows[3] >> k & 1) & det2(r2, 6)
        bad += s != K
    return bad

def partC(m, seed, q=0.5):
    rng = random.Random(seed)
    def hv():
        return rng.randrange(64) if rng.random() < q else 0
    A1 = range(m); B = range(m); C = range(m); D = range(m); E = range(m)
    x = [[rng.randint(0, 1) for _ in C] for _ in A1]
    y = [[rng.randint(0, 1) for _ in D] for _ in B]
    GLab = [[rng.randint(0, 1) for _ in B] for _ in A1]
    GRcd = [[rng.randint(0, 1) for _ in D] for _ in C]
    GRcg = [[rng.randint(0, 1) for _ in E] for _ in C]
    GRdg = [[rng.randint(0, 1) for _ in E] for _ in D]
    had = [[hv() for _ in D] for _ in A1]; hag = [[hv() for _ in E] for _ in A1]
    hbc = [[hv() for _ in C] for _ in B]; hbg = [[hv() for _ in E] for _ in B]
    hxc = [hv() for _ in C]; hxd = [hv() for _ in D]
    T = [[[0] * m for _ in B] for _ in A1]
    for a in A1:
        for b in B:
            if not GLab[a][b]: continue
            for gg in E:
                s = 0
                for c in C:
                    if not (x[a][c] and GRcg[c][gg]): continue
                    for d in D:
                        if y[b][d] and GRdg[d][gg] and GRcd[c][d]:
                            s ^= det2([had[a][d], hag[a][gg], hbc[b][c], hbg[b][gg], hxc[c], hxd[d]], 6)
                T[a][b][gg] = s
    return -math.log2(arank_prob(T, m, m, m))

def _main():
    tot = 0; badA = 0
    for s in range(3):
        n, b = partA(1595 + s); tot += n; badA += b
    print('partA toggles', tot, 'failures', badA)
    print('partB Laplace failures', partB(7))
    for m, ns in ((4, 6), (6, 6), (8, 4), (10, 2)):
        v = [partC(m, 10 * m + i) for i in range(ns)]
        print('partC q=0.5 m', m, 'mean arank', round(sum(v) / ns, 2), 'min', round(min(v), 2), 'mean/m', round(sum(v) / ns / m, 3))

def _mainq1():
    for m, ns in ((4, 6), (6, 6), (8, 4), (10, 2)):
        v = [partC(m, 10 * m + i, 1.0) for i in range(ns)]
        print('partC q=1 m', m, 'mean arank', round(sum(v) / ns, 2), 'min', round(min(v), 2), 'mean/m', round(sum(v) / ns / m, 3))

if __name__ == '__main__':
    _main()
    _mainq1()
