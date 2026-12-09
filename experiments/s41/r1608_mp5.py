"""Round 1608 (R650): multipartite s = 5.
F[(p1,p3),(p2,p4)] = sum over v in P5 of det8[u(p1p2), v(p1p4), w(p3p2), z(p3p4), a(p1v), b(p2v), c(p3v), d(p4v)].
(1) Unit-row reduction: det8 with rows e_i, e_j, e_l, e_k in the u, v, w, z positions equals the 4 x 4 minor of
    [a; b; c; d] on the columns [8] - {i, j, l, k} (0 if not distinct). Random sampling, 20000 cases.
(2) NONDEGENERACY: for every nonempty Delta in [8] there are distinct i, l, k such that the linear form in b
    beta -> sum over j in Delta - {i,l,k} of minor_([8] - {i,j,l,k})(alpha, beta, gamma, delta) is not identically zero
    (witnessed by random alpha, gamma, delta). Exhaustive over the 255 sets Delta.
(3) Monte Carlo of rank F / m^2."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def minor(rows, cols):
    sub = []
    for r in rows:
        s = 0
        for t, c in enumerate(cols):
            s |= (r >> c & 1) << t
        sub.append(s)
    return det2(sub, len(cols))

def check1(rng):
    bad = 0
    for _ in range(20000):
        i, j, l, k = (rng.randrange(8) for _ in range(4))
        a, b, c, d = (rng.randrange(256) for _ in range(4))
        lhs = det2([1 << i, 1 << j, 1 << l, 1 << k, a, b, c, d], 8)
        if len({i, j, l, k}) < 4: rhs = 0
        else: rhs = minor([a, b, c, d], [t for t in range(8) if t not in (i, j, l, k)])
        bad += lhs != rhs
    return bad

def check2(rng):
    bad = 0
    for D in range(1, 256):
        found = False
        for i, l, k in itertools.permutations(range(8), 3):
            for _ in range(6):
                al, ga, de = rng.randrange(256), rng.randrange(256), rng.randrange(256)
                form = 0
                for bt in range(8):
                    beta = 1 << bt; val = 0
                    for j in range(8):
                        if D >> j & 1 and j not in (i, l, k):
                            val ^= minor([al, beta, ga, de], [t for t in range(8) if t not in (i, j, l, k)])
                    form |= val << bt
                if form: found = True; break
            if found: break
        bad += not found
    return bad

def mc(m, seed):
    rng = random.Random(seed)
    R = lambda: [[rng.randrange(256) for _ in range(m)] for _ in range(m)]
    u, v, w, z, a, b, c, d = R(), R(), R(), R(), R(), R(), R(), R()
    rows = []
    for p1 in range(m):
        for p3 in range(m):
            r = 0
            for p2 in range(m):
                for p4 in range(m):
                    s = 0
                    for q in range(m):
                        s ^= det2([u[p1][p2], v[p1][p4], w[p3][p2], z[p3][p4], a[p1][q], b[p2][q], c[p3][q], d[p4][q]], 8)
                    if s: r |= 1 << (p2 * m + p4)
            rows.append(r)
    return rank2(rows, m * m)

def _main():
    rng = random.Random(1608)
    print('(1) unit-row reduction failures', check1(rng), 'of 20000')
    print('(2) nondegeneracy failures', check2(rng), 'of 255 sets Delta')
    for m in (3, 4, 6, 8):
        rs = [mc(m, 10 * m + s) for s in range(2)]
        print('(3) m', m, 'rank F', rs, 'mean / m^2', round(sum(rs) / 2 / m / m, 3))

if __name__ == '__main__':
    _main()
