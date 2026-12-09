"""Round 1610 (R652) exact check for the general-s document, s = 5, m = 2 and 3:
for every (p3, p4, k): sum over (p1,p2) of x(p1,p3) y(p2,p4) sum over v5 of det8[u, v, w, e_k, a, b, c, d]
 = sum over p2 of y(p2,p4) sum over l of w_l(p3p2) sum over p1 of x(p1,p3) sum over j of v_j(p1p4) <u(p1p2), mu_(j,l)(p1,p2)>,
mu_(j,l)(p1,p2)_i = sum over v5 of minor([a(p1v5), b(p2v5), c(p3v5), d(p4v5)], [8] - {i,j,l,k}) (0 unless distinct).
This is the full chain of linearizations (z, then w, then v, then u) used in proofs/SGEN_MULTIPARTITE_CLAUDE.md."""
import random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1608_mp5 import minor

def run(m, seed):
    rng = random.Random(seed)
    R = lambda: [[rng.randrange(256) for _ in range(m)] for _ in range(m)]
    u, v, w, a, b, c, d = R(), R(), R(), R(), R(), R(), R()
    x = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]
    y = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]
    bad = 0
    for p3 in range(m):
        for p4 in range(m):
            for k in range(8):
                direct = 0
                for p1 in range(m):
                    for p2 in range(m):
                        if x[p1][p3] and y[p2][p4]:
                            for q in range(m):
                                direct ^= det2([u[p1][p2], v[p1][p4], w[p3][p2], 1 << k, a[p1][q], b[p2][q], c[p3][q], d[p4][q]], 8)
                via = 0
                for p2 in range(m):
                    if not y[p2][p4]: continue
                    for l in range(8):
                        if not (w[p3][p2] >> l & 1): continue
                        for p1 in range(m):
                            if not x[p1][p3]: continue
                            for j in range(8):
                                if not (v[p1][p4] >> j & 1): continue
                                for i in range(8):
                                    if not (u[p1][p2] >> i & 1): continue
                                    if len({i, j, l, k}) < 4: continue
                                    cols = [t for t in range(8) if t not in (i, j, l, k)]
                                    for q in range(m):
                                        via ^= minor([a[p1][q], b[p2][q], c[p3][q], d[p4][q]], cols)
                bad += direct != via
    return bad, m * m * 8

if __name__ == '__main__':
    tb = tn = 0
    for m, seeds in ((2, 6), (3, 2)):
        for s in range(seeds):
            b, n = run(m, 1610 + 10 * m + s); tb += b; tn += n
    print('full linearization chain s = 5: conditions', tn, 'failures', tb)
