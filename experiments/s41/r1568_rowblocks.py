"""Round 1568: row-block structure of the CYCLE-FLAT matrix given everything except U on A x D.

Row block a (rows (a,c)) depends only on the bits U[a, .]; column blocks d are disjoint.
(1) exact check: toggling U[a,d] changes only rows of block a (and only columns of block d);
(2) distribution of rank F over U (exact enumeration m = 4, sampling m = 5, 6) for fixed
    conditioning, with the per-row-block ranks and the 'dispersion' loss
    sum_a rank R_a - rank F.
"""
import random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1565_pivot import make, Fmat

rng = random.Random(1568)
# (1)
bad = 0; n = 0
for m in (3, 4):
    for _ in range(10):
        GL, GR, S, U, V = make(m, 0.6, 0.7, rng)
        F0 = Fmat(m, GL, GR, S, U, V)
        for a in range(m):
            for d in range(m, 2 * m):
                U2 = dict(U); U2[(a, d)] = not U[(a, d)]
                F1 = Fmat(m, GL, GR, S, U2, V)
                cmask = sum(1 << ((d - m) * m + i) for i in range(m))
                for row in range(m * m):
                    diff = F0[row] ^ F1[row]
                    n += 1
                    if diff and (row // m != a or diff & ~cmask):
                        bad += 1
print('row-block toggle locality: %d row checks, failures %d' % (n, bad))

for m, p, q, T in ((4, 0.7, 0.8, 0), (5, 0.7, 0.8, 3000), (6, 0.7, 0.8, 1500)):
    for rep in range(3):
        GL, GR, S, U, V = make(m, p, q, rng)
        AD = [(a, d) for a in range(m) for d in range(m, 2 * m) if S[(a, d)]]
        ranks = []; loss = []
        def one(Ux):
            F = Fmat(m, GL, GR, S, Ux, V)
            r = rank_big(F)
            rb = sum(rank_big(F[a * m:(a + 1) * m]) for a in range(m))
            return r, rb - r
        if T == 0:
            for mask in range(1 << len(AD)):
                Ux = dict(U)
                for t, e in enumerate(AD):
                    Ux[e] = bool(mask >> t & 1)
                r, l = one(Ux); ranks.append(r); loss.append(l)
        else:
            for _ in range(T):
                Ux = dict(U)
                for e in AD:
                    Ux[e] = rng.random() < 0.5
                r, l = one(Ux); ranks.append(r); loss.append(l)
        K = len(ranks)
        mx = max(ranks)
        hist = {}
        for r in ranks:
            hist[r] = hist.get(r, 0) + 1
        low = sorted(hist)[:4]
        print('m=%d rep=%d bits=%d samples=%d max rank=%d mean rank=%.1f mean dispersion loss=%.1f  lowest ranks: %s' % (
            m, rep, len(AD), K, mx, sum(ranks) / K, sum(loss) / K, ', '.join('%d:%.2g' % (r, hist[r] / K) for r in low)))
        sys.stdout.flush()
