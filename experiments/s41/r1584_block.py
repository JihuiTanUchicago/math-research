"""Round 1584: BLOCK-ARANK (R626) exact checks.
(1) For P = z x^T A y (one z coordinate, X rows, Y columns, A of rank rho over F2):
    2^(-arank) = 1/8 + (7/8) 4^(-rho).
(2) For a block-disjoint sum (two blocks), E_S 2^(-arank_S) = prod over blocks of
    (1 - q + q E_S(1/8 + 7/8 4^(-rank A[X_S, Y_S]))), enumeration over S.
(3) Sharp C1459 for this class: the per-block ratio is minimized at rho = 1 for q <= 0.7
    (grid q = 0.001..0.700, rho = 1..400, and the limit rho -> infinity)."""
import itertools, random, math, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1582_rates import EH
rng = random.Random(1584)
bad = 0; n = 0
for _ in range(40):
    r = rng.randint(1, 3); s = rng.randint(1, 3)
    A = [[rng.random() < 0.6 for _ in range(s)] for _ in range(r)]
    rho = rank_big([sum(1 << j for j in range(s) if A[i][j]) for i in range(r)])
    N = 1 + r + s
    P = [(1 << 0) | (1 << (1 + i)) | (1 << (1 + r + j)) for i in range(r) for j in range(s) if A[i][j]]
    if not P: continue
    val = EH(P, N, list(range(N)))
    n += 1
    if abs(val - (1 / 8 + 7 / 8 * 4 ** (-rho))) > 1e-12: bad += 1; print('FAIL1', A, val, rho)
print('(1) BLOCK-ARANK: %d blocks, failures %d' % (n, bad))
bad2 = 0; n2 = 0
for _ in range(10):
    blocks = []
    off = 0; P = []
    for b in range(2):
        r = rng.randint(1, 2); s = rng.randint(1, 2)
        A = [[rng.random() < 0.7 for _ in range(s)] for _ in range(r)]
        z = off; X = list(range(off + 1, off + 1 + r)); Y = list(range(off + 1 + r, off + 1 + r + s))
        P += [(1 << z) | (1 << X[i]) | (1 << Y[j]) for i in range(r) for j in range(s) if A[i][j]]
        blocks.append((z, X, Y, A)); off += 1 + r + s
    N = off
    for q in (0.4, 0.7):
        lhs = 0.0
        for Sm in range(1 << N):
            S = [v for v in range(N) if Sm >> v & 1]
            lhs += q ** len(S) * (1 - q) ** (N - len(S)) * EH(P, N, S)
        rhs = 1.0
        for (z, X, Y, A) in blocks:
            e = 0.0
            for xm in range(1 << len(X)):
                for ym in range(1 << len(Y)):
                    w = q ** (bin(xm).count('1') + bin(ym).count('1')) * (1 - q) ** (len(X) + len(Y) - bin(xm).count('1') - bin(ym).count('1'))
                    rows = [sum(1 << j for j in range(len(Y)) if (ym >> j & 1) and A[i][j]) for i in range(len(X)) if xm >> i & 1]
                    e += w * (1 / 8 + 7 / 8 * 4 ** (-rank_big(rows)))
            rhs *= (1 - q + q * e)
        n2 += 1
        if abs(lhs - rhs) > 1e-9: bad2 += 1; print('FAIL2', lhs, rhs)
print('(2) block-disjoint factorization: %d cases, failures %d' % (n2, bad2))
a1 = -math.log2(11 / 32); worst = 9
for i in range(1, 701):
    q = i / 1000
    k = math.log2(1 / (1 - 21 * q ** 3 / 32)) / a1
    for rho in list(range(2, 401)):
        g = -math.log2(1 - (21 * q / 32) * (1 - (1 - q * q) ** rho)); a = -math.log2(1 / 8 + 7 / 8 * 4 ** (-rho))
        worst = min(worst, g / a / k)
    worst = min(worst, (-math.log2(1 - 21 * q / 32)) / 3 / k)
print('(3) min over q <= 0.7, rho >= 2 (and rho -> infinity) of (per-block lower bound)/(kappa arank): %.4f' % worst)
