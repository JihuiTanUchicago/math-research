"""Round 1609 (R651): multipartite s = 6, D - 2 = 13.
Row order: u(p1p2), v(p1p4), w(p3p2), z(p3p4), a5, b5, c5, d5, a6, b6, c6, d6, e(v5v6) (a = p1-apex, b = p2-apex, ...).
(1) unit-row reduction: det13 with unit rows e_i, e_j, e_l, e_k in the u, v, w, z positions = 9 x 9 minor of the
    apex rows on [13] - {i,j,l,k}; 5000 random cases.
(2) NONDEGENERACY: for every nonempty Delta in [13], some distinct (i,l,k) and some apex vectors make
    sum over j in Delta - {i,l,k} of minor_([13]-{i,j,l,k}) nonzero; the polynomial is bilinear in (b5, b6)
    (two p2-private rows), so a nonzero polynomial is nonzero with probability >= 1/4 over (b5, b6).
    Exhaustive over the 8191 sets Delta, witnesses by random search.
(3) Monte Carlo of rank F / m^2."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2
from r1608_mp5 import minor

def check1(rng):
    bad = 0
    for _ in range(5000):
        i, j, l, k = (rng.randrange(13) for _ in range(4))
        ap = [rng.randrange(1 << 13) for _ in range(9)]
        lhs = det2([1 << i, 1 << j, 1 << l, 1 << k] + ap, 13)
        rhs = 0 if len({i, j, l, k}) < 4 else minor(ap, [t for t in range(13) if t not in (i, j, l, k)])
        bad += lhs != rhs
    return bad

def check2(rng):
    bad = 0; tries_hist = []
    for D in range(1, 1 << 13):
        found = False
        for t in range(400):
            i, l, k = rng.sample(range(13), 3)
            ap = [rng.randrange(1 << 13) for _ in range(9)]
            val = 0
            for j in range(13):
                if D >> j & 1 and j not in (i, l, k):
                    val ^= minor(ap, [c for c in range(13) if c not in (i, j, l, k)])
            if val: found = True; tries_hist.append(t + 1); break
        bad += not found
    return bad, max(tries_hist), sum(tries_hist) / len(tries_hist)

def mc(m, seed):
    rng = random.Random(seed)
    R = lambda: [[rng.randrange(1 << 13) for _ in range(m)] for _ in range(m)]
    u, v, w, z = R(), R(), R(), R()
    a5, b5, c5, d5, a6, b6, c6, d6, e = R(), R(), R(), R(), R(), R(), R(), R(), R()
    rows = []
    for p1 in range(m):
        for p3 in range(m):
            r = 0
            for p2 in range(m):
                for p4 in range(m):
                    s = 0
                    for q5 in range(m):
                        for q6 in range(m):
                            s ^= det2([u[p1][p2], v[p1][p4], w[p3][p2], z[p3][p4], a5[p1][q5], b5[p2][q5], c5[p3][q5],
                                       d5[p4][q5], a6[p1][q6], b6[p2][q6], c6[p3][q6], d6[p4][q6], e[q5][q6]], 13)
                    if s: r |= 1 << (p2 * m + p4)
            rows.append(r)
    return rank2(rows, m * m)

def _main():
    rng = random.Random(1609)
    print('(1) unit-row reduction failures', check1(rng), 'of 5000')
    b, mx, avg = check2(rng)
    print('(2) NONDEGENERACY failures', b, 'of 8191; max tries', mx, 'mean tries', round(avg, 2))
    for m in (2, 3, 4, 5):
        rs = [mc(m, 7 * m + s) for s in range(2)]
        print('(3) m', m, 'rank F', rs, 'mean / m^2', round(sum(rs) / 2 / m / m, 3))

if __name__ == '__main__':
    _main()

def check4(rng):
    """Laplace identity used in the general NONDEGENERACY proof: for an r x (r+1) matrix A and a row chi,
    det[A; chi] = sum over j with chi_j = 1 of minor(A, columns - {j}); random r in 3..9."""
    bad = 0
    for _ in range(3000):
        r = rng.randint(3, 9); n = r + 1
        A = [rng.randrange(1 << n) for _ in range(r)]; chi = rng.randrange(1 << n)
        lhs = det2(A + [chi], n)
        rhs = 0
        for j in range(n):
            if chi >> j & 1: rhs ^= minor(A, [c for c in range(n) if c != j])
        bad += lhs != rhs
    return bad

if __name__ == '__main__':
    print('(4) Laplace identity failures', check4(random.Random(4)), 'of 3000')
