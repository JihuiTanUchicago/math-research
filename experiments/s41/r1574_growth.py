"""Round 1574: rank growth of N = sum_(d in J) E_d (E_d = G_L o (lambda_d kappa_d^T) on R x C1)
as a function of |J|, at p = e^-2, q = 2p, m = 60, 100, 150; and the lower tail of rank at
|J| = p m (the typical number of selected d).  Also exact check (small m) of the bound
rank(sum_(d in J) E_d) <= sum_(d in J) rank(E_d) <= |J| and rank(E_d) <= 1 per d? no:
E_d = G_L restricted to supp(lambda_d) x supp(kappa_d), which can have large rank."""
import random, math, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
rng = random.Random(1574)
p = math.exp(-2); q = 2 * p
for m in (60, 100, 150):
    Lam = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
    K = [[rng.random() < q / 2 for _ in range(m)] for _ in range(m)]
    GL = [[rng.random() < p for _ in range(m)] for _ in range(m)]
    R = [a for a in range(m) if rng.random() < q]
    C1 = [b for b in range(m) if rng.random() < q]
    Ed = []
    for d in range(m):
        rows = []
        for a in R:
            x = 0
            if Lam[a][d]:
                for jj, b in enumerate(C1):
                    if K[d][b] and GL[a][b]:
                        x |= 1 << jj
            rows.append(x)
        Ed.append(rows)
    single = sorted(rank_big(E) for E in Ed)
    line = []
    for j in (1, 2, 4, 8, 16, 32):
        rs = []
        for _ in range(200):
            J = rng.sample(range(m), j)
            rows = [0] * len(R)
            for d in J:
                rows = [a ^ b for a, b in zip(rows, Ed[d])]
            rs.append(rank_big(rows))
        line.append('%d:%.1f' % (j, sum(rs) / len(rs)))
    tail = []
    for _ in range(1000):
        J = [d for d in range(m) if rng.random() < p]
        rows = [0] * len(R)
        for d in J:
            rows = [a ^ b for a, b in zip(rows, Ed[d])]
        tail.append(rank_big(rows))
    tail.sort()
    print('m=%3d |R|=%d |C1|=%d  median single rank E_d=%d  mean rank by |J|: %s  | J p-biased: mean %.1f, P(rank<2)=%.3f, 5%%-quantile %d' % (
        m, len(R), len(C1), single[m // 2], ' '.join(line), sum(tail) / len(tail), sum(t < 2 for t in tail) / len(tail), tail[len(tail) // 20]))
    sys.stdout.flush()
