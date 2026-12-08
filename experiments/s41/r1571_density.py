"""Round 1571: density version C1450: fraction of w in F2^m (w != 0) with
rank((G_L o (Lambda D_w K))[R, C']) < tau, for tau = 2, 3 and m = 6..12 (Monte Carlo)."""
import random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
rng = random.Random(15712)
for p, q in ((0.5, 0.5), (0.7, 0.8)):
    for m in (6, 8, 10, 12):
        fr2 = []; fr3 = []
        for _ in range(4):
            Lam = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
            K = [[rng.random() < q / 2 for _ in range(m)] for _ in range(m)]
            GL = [[rng.random() < p for _ in range(m)] for _ in range(m)]
            R = [a for a in range(m) if rng.random() < q]
            C1 = [b for b in range(m) if rng.random() < q]
            # column vectors: for each d, matrix E_d rows a in R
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
            c2 = c3 = 0
            ws = range(1, 1 << m) if m <= 10 else [rng.randrange(1, 1 << m) for _ in range(1500)]
            tot = 0
            for w in ws:
                rows = [0] * len(R)
                for d in range(m):
                    if w >> d & 1:
                        rows = [a ^ b for a, b in zip(rows, Ed[d])]
                r = rank_big(rows); tot += 1
                c2 += r < 2; c3 += r < 3
            fr2.append(c2 / tot); fr3.append(c3 / tot)
        print('p=%.1f q=%.1f m=%2d frac(rank<2): %s  frac(rank<3): %s' % (p, q, m, ' '.join('%.4f' % f for f in fr2), ' '.join('%.4f' % f for f in fr3)))
        sys.stdout.flush()
