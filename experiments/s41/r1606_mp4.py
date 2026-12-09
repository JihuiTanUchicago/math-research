"""Round 1606 (R648): C1474 for s = 4 (multipartite, p = 1/2).
F[(p1,p3),(p2,p4)] = det[u(p1p2), v(p1p4), w(p3p2), z(p3p4)] over F2 (rows of a 4 x 4 matrix, entries in F2^4).
(1) Levi-Civita: det = sum_k z_k omega_k, omega_k = sum over distinct (i,j,l) != k of u_i v_j w_l (exhaustive, 2^16).
(2) For every nonempty Delta in [4] there are l != k with c_i = sum over j in Delta of eps(i,j,l,k) not all 0 (exhaustive).
(3) Factorization identity: x^T W_(p3 p4, k) y = row (p3,k) of N(x,v at p4) applied to y_(p4), small m, exact.
(4) Monte Carlo: rank F / m^2."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def eps(i, j, l, k):
    return 1 if len({i, j, l, k}) == 4 else 0

def check1():
    bad = 0
    for u, v, w, z in itertools.product(range(16), repeat=4):
        d = det2([u, v, w, z], 4)
        s = 0
        for k in range(4):
            if z >> k & 1:
                for i, j, l in itertools.permutations(range(4), 3):
                    s ^= eps(i, j, l, k) & (u >> i & 1) & (v >> j & 1) & (w >> l & 1)
        bad += d != s
    return bad

def check2():
    bad = 0
    for D in range(1, 16):
        ok = False
        for l, k in itertools.permutations(range(4), 2):
            c = [sum(eps(i, j, l, k) for j in range(4) if D >> j & 1) % 2 for i in range(4)]
            if any(c): ok = True
        bad += not ok
    return bad

def check3(seed):
    rng = random.Random(seed); m = 3; bad = 0
    u = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]  # u[p1][p2]
    v = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]  # v[p1][p4]
    w = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]  # w[p3][p2]
    x = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]  # x[p1][p3]
    y = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]  # y[p2][p4]
    for p3 in range(m):
        for p4 in range(m):
            for k in range(4):
                # direct: sum over p1,p2 x y * coefficient of z_k in det
                direct = 0
                for p1 in range(m):
                    for p2 in range(m):
                        if x[p1][p3] and y[p2][p4]:
                            direct ^= det2([u[p1][p2], v[p1][p4], w[p3][p2], 1 << k], 4)
                # via N: row (p3,k) over p2 = sum_l w_l(p3,p2) r_l[p2], r_l[p2] = sum_p1 x(p1,p3) sum_(i,j) eps u_i(p1p2) v_j(p1p4)
                via = 0
                for p2 in range(m):
                    if not y[p2][p4]: continue
                    for l in range(4):
                        if not (w[p3][p2] >> l & 1): continue
                        r = 0
                        for p1 in range(m):
                            if not x[p1][p3]: continue
                            for i in range(4):
                                for j in range(4):
                                    r ^= eps(i, j, l, k) & (u[p1][p2] >> i & 1) & (v[p1][p4] >> j & 1)
                        via ^= r
                bad += direct != via
    return bad

def mc(m, seed):
    rng = random.Random(seed)
    u = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]
    v = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]
    w = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]
    z = [[rng.randrange(16) for _ in range(m)] for _ in range(m)]
    rows = []
    for p1 in range(m):
        for p3 in range(m):
            r = 0
            for p2 in range(m):
                for p4 in range(m):
                    if det2([u[p1][p2], v[p1][p4], w[p3][p2], z[p3][p4]], 4):
                        r |= 1 << (p2 * m + p4)
            rows.append(r)
    return rank2(rows, m * m)

def _main():
    print('(1) Levi-Civita failures', check1(), 'of 65536')
    print('(2) nonzero c-vector failures', check2(), 'of 15')
    print('(3) factorization failures', sum(check3(s) for s in range(10)), 'of', 10 * 36)
    for m in (4, 6, 8, 12, 16):
        rs = [mc(m, 100 * m + s) for s in range(3)]
        print('(4) m', m, 'rank F', rs, 'mean / m^2', round(sum(rs) / 3 / m / m, 3))

if __name__ == '__main__':
    _main()
