"""Round 1573: C1450 near the planted parameters p = e^-2, q = 2p.
For random dense Lambda (density 1/2), K (density q/2), G_L (density p), R, C1 (q-random):
 dens_L  = fraction of uniform w in F2^m with rank((sum w_d E_d)[R,C1]) < 2   (C1450 needs
           dens_L <= 2^(-gamma m) (2 max(p,1-p))^(-m) = 2^(-m (0.791 + gamma)))
 P_low   = P(rank(N_u[R,C1]) < 2) for u p-biased (the quantity phi actually needs)
Sampling: 3000 w and 3000 u per instance, 4 instances, m = 10, 20, 30, 40.
"""
import random, math, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
rng = random.Random(1573)
p = math.exp(-2); q = 2 * p
for m in (10, 20, 30, 40):
    outL = []; outP = []; sizes = []
    for _ in range(4):
        Lam = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
        K = [[rng.random() < q / 2 for _ in range(m)] for _ in range(m)]
        GL = [[rng.random() < p for _ in range(m)] for _ in range(m)]
        R = [a for a in range(m) if rng.random() < q]
        C1 = [b for b in range(m) if rng.random() < q]
        sizes.append((len(R), len(C1)))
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
        def rk(sel):
            rows = [0] * len(R)
            for d in sel:
                rows = [a ^ b for a, b in zip(rows, Ed[d])]
            return rank_big(rows)
        T = 3000
        cl = sum(rk([d for d in range(m) if rng.random() < 0.5]) < 2 for _ in range(T)) / T
        cp = sum(rk([d for d in range(m) if rng.random() < p]) < 2 for _ in range(T)) / T
        outL.append(cl); outP.append(cp)
    need = 2.0 ** (-0.791 * m)
    print('m=%2d |R|,|C1| %s  dens_L %s  (needed <= %.2g)  P_low(u p-biased) %s' % (
        m, sizes, ' '.join('%.3f' % x for x in outL), need, ' '.join('%.3f' % x for x in outP)))
    sys.stdout.flush()
