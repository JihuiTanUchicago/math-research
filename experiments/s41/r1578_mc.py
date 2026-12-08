"""Round 1578 (1): end-to-end Monte Carlo of E 2^(-rank F/2) for the CYCLE-FLAT matrix."""
import random, math, sys, time
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1565_pivot import make, Fmat
rng = random.Random(1578)
t0 = time.time()
for p, q in ((0.5, 0.5), (0.3, 0.6)):
    for m in (8, 12, 16, 20, 24):
        T = 12 if m <= 16 else 4
        ranks = []
        for _ in range(T):
            GL, GR, S, U, V = make(m, p, q, rng)
            ranks.append(rank_big(Fmat(m, GL, GR, S, U, V)))
            if time.time() - t0 > 480: break
        E = sum(2.0 ** (-r / 2) for r in ranks) / len(ranks)
        print('p=%.1f q=%.1f m=%2d samples=%d mean rank=%.1f min=%d  -log2 E/m^2=%.3f  mean rank/m^2=%.3f' % (
            p, q, m, len(ranks), sum(ranks) / len(ranks), min(ranks), -math.log2(E) / m ** 2, sum(ranks) / len(ranks) / m ** 2))
        sys.stdout.flush()
        if time.time() - t0 > 480: break
