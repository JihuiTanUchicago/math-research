"""Round 1571: R614 checks.
(1) HYPERCUBE lemma: for matrices X, E_1..E_m and B = {u in F2^m : rank(X + sum u_d E_d) < t},
    every difference u + u1 (u, u1 in B) has rank(sum (u+u1)_d E_d) < 2t.
(2) DIAG-PIVOT: if Q has ones at a matching (i, pi(i)), i < t, then for G with iid Bernoulli(p)
    entries, E 2^(-rank(G o Q)) <= E 2^(-Bin(t, min(p, 1-p))) (exact enumeration, small t).
(3) Monte Carlo of C1450: min over nonzero w of rank((G_L o (Lambda D_w K))[R, C']) for random
    dense Lambda, K = y o s (density q/2), R, C' q-random; m = 6, 8, 10.
"""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big

def mat_rank(rows):
    return rank_big(list(rows))

rng = random.Random(1571)
# (1)
bad = 0; n1 = 0
for _ in range(60):
    m = rng.randint(3, 6); k = rng.randint(3, 6)
    X = [rng.randrange(1 << k) for _ in range(k)]
    E = [[rng.randrange(1 << k) if rng.random() < 0.6 else 0 for _ in range(k)] for _ in range(m)]
    t = rng.randint(1, k)
    def M(u):
        rows = list(X)
        for d in range(m):
            if u >> d & 1:
                rows = [a ^ b for a, b in zip(rows, E[d])]
        return rows
    def S(w):
        rows = [0] * k
        for d in range(m):
            if w >> d & 1:
                rows = [a ^ b for a, b in zip(rows, E[d])]
        return rows
    B = [u for u in range(1 << m) if mat_rank(M(u)) < t]
    for u in B:
        for u1 in B:
            n1 += 1
            if mat_rank(S(u ^ u1)) >= 2 * t:
                bad += 1
print('HYPERCUBE: %d pairs, failures %d' % (n1, bad))

# (2)
bad2 = 0; n2 = 0
for t in (2, 3):
    for _ in range(15):
        perm = list(range(t)); rng.shuffle(perm)
        Q = [[1 if perm[i] == j else (1 if rng.random() < 0.5 else 0) for j in range(t)] for i in range(t)]
        supp = [(i, j) for i in range(t) for j in range(t) if Q[i][j]]
        for p in (0.2, 0.5, 0.8):
            lhs = 0.0
            for bits in itertools.product((0, 1), repeat=len(supp)):
                w = 1.0
                rows = [0] * t
                for (i, j), b in zip(supp, bits):
                    w *= p if b else 1 - p
                    if b:
                        rows[i] |= 1 << j
                lhs += w * 2.0 ** (-mat_rank(rows))
            pp = min(p, 1 - p)
            rhs = sum(math_c * pp ** k * (1 - pp) ** (t - k) * 2.0 ** (-k) for k, math_c in ((k, len(list(itertools.combinations(range(t), k)))) for k in range(t + 1)))
            n2 += 1
            if lhs > rhs + 1e-12:
                bad2 += 1; print('DIAG FAIL', t, p, lhs, rhs)
print('DIAG-PIVOT: %d cases, failures %d' % (n2, bad2))

# (3)
for p, q in ((0.5, 0.5), (0.7, 0.8)):
    for m in (6, 8, 10):
        mins = []
        for _ in range(6):
            Lam = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
            K = [[rng.random() < q / 2 for _ in range(m)] for _ in range(m)]   # K[d][b]
            GL = [[rng.random() < p for _ in range(m)] for _ in range(m)]
            R = [a for a in range(m) if rng.random() < q]
            C1 = [b for b in range(m) if rng.random() < q]
            best = 10 ** 9
            for w in range(1, 1 << m):
                rows = []
                for a in R:
                    x = 0
                    for jj, b in enumerate(C1):
                        s = 0
                        for d in range(m):
                            if w >> d & 1:
                                s ^= Lam[a][d] & K[d][b]
                        if s and GL[a][b]:
                            x |= 1 << jj
                    rows.append(x)
                best = min(best, mat_rank(rows))
                if best == 0:
                    break
            mins.append((best, len(R), len(C1)))
        print('p=%.1f q=%.1f m=%2d min-rank over w != 0 (|R|,|C1|): %s' % (p, q, m, ' '.join('%d(%d,%d)' % x for x in mins)))
        sys.stdout.flush()
