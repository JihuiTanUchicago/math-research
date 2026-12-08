"""Round 1591: R633 checks for the 6-clique parity.
Free variables: cross edges L x R; fixed G_L, G_R. Top degree 9 (3 + 3 splits).
Claim (DET form): the coefficient of z_ac z_bd (a, b in L; c, d in R) in D_h1 ... D_h7 P equals
  G_L[a,b] G_R[c,d] sum over x in L - {a,b}, g in R - {c,d} of G_L[a,x] G_L[b,x] G_R[c,g] G_R[d,g]
     det over F2 of the 7 x 7 matrix [h_j(e_i)], e = (ad, ag, bc, bg, xc, xd, xg)
(the symmetric sum over bijections is a permanent, equal to the determinant mod 2).
Check by finite differences of the full 6-clique parity (|L| = |R| = 4).
Also records the support of the h1-coefficient of an edge a0 d0 across rows (leakage via apex x = a0)."""
import itertools, random
rng = random.Random(1591)
def det2(rows, n):
    rows = list(rows); r = 0
    for col in range(n):
        piv = None
        for i in range(r, n):
            if rows[i] >> col & 1: piv = i; break
        if piv is None: return 0
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(n):
            if i != r and rows[i] >> col & 1: rows[i] ^= rows[r]
        r += 1
    return 1
def _main():
    bad = 0; n = 0
    for trial in range(6):
        L = [0, 1, 2, 3]; R = [4, 5, 6, 7]; V = L + R
        G = {}
        for u, v in itertools.combinations(V, 2):
            if (u in L) == (v in L): G[(u, v)] = rng.random() < 0.7
        cross = [(a, c) for a in L for c in R]; idx = {e: i for i, e in enumerate(cross)}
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
        def Q(z):
            s = 0
            for T in range(128):
                w = z
                for i in range(7):
                    if T >> i & 1: w ^= hs[i]
                s ^= P(w)
            return s
        def hb(i, u, v):
            if u > v: u, v = v, u
            return (hs[i] >> idx[(u, v)]) & 1
        for _ in range(3):
            a, b = rng.sample(L, 2); c, d = rng.sample(R, 2)
            e = 1 << idx[(a, c)]; f = 1 << idx[(b, d)]
            coef = Q(e ^ f) ^ Q(e) ^ Q(f) ^ Q(0)
            tot = 0
            for x in L:
                if x in (a, b): continue
                for gg in R:
                    if gg in (c, d): continue
                    if not (g(a, x) and g(b, x) and g(c, gg) and g(d, gg)): continue
                    es = [(a, d), (a, gg), (b, c), (b, gg), (x, c), (x, d), (x, gg)]
                    rows = [sum(hb(j, *es[i]) << j for j in range(7)) for i in range(7)]
                    tot ^= det2(rows, 7)
            want = g(a, b) & g(c, d) & tot
            n += 1
            if coef != want: bad += 1
    print('R633 DET form for the 6-clique parity: %d coefficients, failures %d' % (n, bad))


if __name__ == '__main__':
    _main()
