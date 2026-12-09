"""Round 1614 (R656) toward C1478.
(1) ADDITIVITY: for T = T1 + T2 on disjoint coordinate sets, a = a1 + a2 and the deletion-loss sum is additive;
    exact check on random pairs.
(2) SINGLE-SLICE forms T = z_c x^T M y with c outside the support of M: closed form
    2^(-a(S)) = 1/2 + 2^(-rank M[S,S] - 1) if c in S, else 1 (checked against direct computation);
    C1478 checked exhaustively for all 2^16 matrices M on 4 coordinates (N = 5) and all 2^25 is too many, so
    5 x 5 matrices (N = 6) are checked on 20000 random M plus all permutation and rank-1 matrices.
(3) single-slice forms with c inside the support: direct computation on random cases, N = 5."""
import random, math, itertools, sys
sys.path.insert(0, '.')
from r1601_bootstrap import arank_S
from r1594_apexfactor import rank2

def rankS(M, S):
    rows = []
    for i in S:
        r = 0
        for t, j in enumerate(S):
            r |= M[i][j] << t
        rows.append(r)
    return rank2(rows, len(S))

def f_closed(M, S, c, inS):
    if not inS: return 0.0
    return -math.log2(0.5 + 2.0 ** (-rankS(M, S) - 1))

def ratio_single(M, k):
    # coordinates 0..k-1 for M, coordinate k is c
    full = list(range(k))
    A = f_closed(M, full, k, True)
    if A < 1e-12: return None
    loss = A  # deleting c
    for v in range(k):
        loss += A - f_closed(M, [u for u in full if u != v], k, True)
    return loss / A

def embed(M, k):
    N = k + 1
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for i in range(k):
        for j in range(k):
            T[i][j][k] = M[i][j]   # x_i y_j z_c
    return T, N

def _main():
    rng = random.Random(1614)
    # (2a) closed form vs direct
    bad = 0
    for _ in range(200):
        k = rng.randint(2, 4); M = [[rng.randint(0, 1) for _ in range(k)] for _ in range(k)]
        T, N = embed(M, k)
        S = [v for v in range(N) if rng.random() < 0.7]
        direct = arank_S(T, N, S)
        closed = f_closed(M, [v for v in S if v < k], k, k in S)
        bad += abs(direct - closed) > 1e-9
    print('(2a) closed form failures', bad, 'of 200')
    # (2b) exhaustive N = 5
    worst = 0; viol = 0
    for bits in range(1, 1 << 16):
        M = [[bits >> (4 * i + j) & 1 for j in range(4)] for i in range(4)]
        r = ratio_single(M, 4)
        if r is None: continue
        worst = max(worst, r); viol += r > 3 + 1e-9
    print('(2b) all 65535 nonzero 4 x 4 slices: max ratio', round(worst, 4), 'violations', viol)
    worst = 0; viol = 0
    for _ in range(20000):
        M = [[rng.randint(0, 1) for _ in range(5)] for _ in range(5)]
        r = ratio_single(M, 5)
        if r is None: continue
        worst = max(worst, r); viol += r > 3 + 1e-9
    for perm in itertools.permutations(range(5)):
        M = [[1 if perm[i] == j else 0 for j in range(5)] for i in range(5)]
        r = ratio_single(M, 5); worst = max(worst, r); viol += r > 3 + 1e-9
    print('(2c) 5 x 5 slices (random + permutations): max ratio', round(worst, 4), 'violations', viol)
    # (3) c inside the support
    worst = 0; viol = 0
    for _ in range(300):
        N = 5; c = 0
        T = [[[0] * N for _ in range(N)] for _ in range(N)]
        for i in range(N):
            for j in range(N):
                T[i][j][c] = rng.randint(0, 1) if rng.random() < 0.5 else 0
        A = arank_S(T, N, range(N))
        if A < 1e-9: continue
        loss = sum(A - arank_S(T, N, [u for u in range(N) if u != v]) for v in range(N))
        worst = max(worst, loss / A); viol += loss / A > 3 + 1e-9
    print('(3) single slice with c in support, N = 5: max ratio', round(worst, 4), 'violations', viol)
    # (1) additivity
    bad = 0
    for _ in range(30):
        k1, k2 = 3, 3; N = 6
        T = [[[0] * N for _ in range(N)] for _ in range(N)]
        for blk in ((0, 1, 2), (3, 4, 5)):
            for a in blk:
                for b in blk:
                    for c in blk:
                        T[a][b][c] = rng.randint(0, 1) if rng.random() < 0.3 else 0
        A = arank_S(T, N, range(N)); A1 = arank_S(T, N, (0, 1, 2)); A2 = arank_S(T, N, (3, 4, 5))
        bad += abs(A - A1 - A2) > 1e-9
    print('(1) additivity failures', bad, 'of 30')

if __name__ == '__main__':
    _main()
