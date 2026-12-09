"""Round 1619 (R661): C1478 for two z-slices T = z_c x^T M y + z_c1 x^T N y.
Closed form (c, c1 in S): 2^(-a(S)) = (1 + 2^(-rk M_S) + 2^(-rk N_S) + 2^(-rk (M+N)_S)) / 4; if only c in S: 1/2 + 2^(-rk M_S - 1).
(1) closed form vs direct enumeration (random, c, c1 outside and inside the supports);
(2) C1478 for ALL pairs of 3 x 3 matrices on coordinates {0,1,2} with c = 3, c1 = 4 (262144 pairs, closed form);
(3) random 4 x 4 pairs (c, c1 outside), and random pairs with c, c1 inside (direct enumeration, N = 4, 5)."""
import random, math, sys
sys.path.insert(0, '.')
from r1594_apexfactor import rank2
from r1601_bootstrap import arank_S

def rk(M, S):
    rows = []
    for i in S:
        r = 0
        for t, j in enumerate(S):
            r |= M[i][j] << t
        rows.append(r)
    return rank2(rows, len(S)) if S else 0

def a_closed(M, N, S, cin, c1in):
    if cin and c1in:
        MN = [[M[i][j] ^ N[i][j] for j in range(len(M))] for i in range(len(M))]
        return -math.log2((1 + 2.0 ** -rk(M, S) + 2.0 ** -rk(N, S) + 2.0 ** -rk(MN, S)) / 4)
    if cin: return -math.log2(0.5 + 2.0 ** (-rk(M, S) - 1))
    if c1in: return -math.log2(0.5 + 2.0 ** (-rk(N, S) - 1))
    return 0.0

def ratio_out(M, N, k):
    full = list(range(k))
    A = a_closed(M, N, full, True, True)
    if A < 1e-12: return None
    loss = (A - a_closed(M, N, full, False, True)) + (A - a_closed(M, N, full, True, False))
    for v in range(k):
        loss += A - a_closed(M, N, [u for u in full if u != v], True, True)
    return loss / A

def to_T(M, N, k, c, c1, Ntot):
    T = [[[0] * Ntot for _ in range(Ntot)] for _ in range(Ntot)]
    for i in range(k):
        for j in range(k):
            T[i][j][c] ^= M[i][j]; T[i][j][c1] ^= N[i][j]
    return T

def _main():
    rng = random.Random(1619)
    bad = 0
    for _ in range(150):
        k = 3; M = [[rng.randint(0, 1) for _ in range(k)] for _ in range(k)]; N = [[rng.randint(0, 1) for _ in range(k)] for _ in range(k)]
        T = to_T(M, N, k, 3, 4, 5)
        S = [v for v in range(5) if rng.random() < 0.75]
        d = arank_S(T, 5, S); cl = a_closed(M, N, [v for v in S if v < 3], 3 in S, 4 in S)
        bad += abs(d - cl) > 1e-9
    print('(1) closed form failures', bad, 'of 150')
    worst = 0; viol = 0; cnt = 0
    for mb in range(1 << 9):
        M = [[mb >> (3 * i + j) & 1 for j in range(3)] for i in range(3)]
        for nb in range(1 << 9):
            N = [[nb >> (3 * i + j) & 1 for j in range(3)] for i in range(3)]
            r = ratio_out(M, N, 3)
            if r is None: continue
            cnt += 1; worst = max(worst, r); viol += r > 3 + 1e-9
    print('(2) all 3 x 3 pairs:', cnt, 'nonzero forms; max ratio', round(worst, 4), '; violations', viol)
    worst = 0; viol = 0
    for _ in range(20000):
        M = [[rng.randint(0, 1) for _ in range(4)] for _ in range(4)]; N = [[rng.randint(0, 1) for _ in range(4)] for _ in range(4)]
        r = ratio_out(M, N, 4)
        if r is None: continue
        worst = max(worst, r); viol += r > 3 + 1e-9
    print('(3a) random 4 x 4 pairs: max ratio', round(worst, 4), 'violations', viol)
    worst = 0; viol = 0
    for _ in range(300):
        Ntot = rng.choice([4, 5]); c, c1 = 0, 1
        T = [[[0] * Ntot for _ in range(Ntot)] for _ in range(Ntot)]
        for i in range(Ntot):
            for j in range(Ntot):
                T[i][j][c] = rng.randint(0, 1) if rng.random() < 0.5 else 0
                T[i][j][c1] = rng.randint(0, 1) if rng.random() < 0.5 else 0
        A = arank_S(T, Ntot, range(Ntot))
        if A < 1e-9: continue
        loss = sum(A - arank_S(T, Ntot, [u for u in range(Ntot) if u != v]) for v in range(Ntot))
        worst = max(worst, loss / A); viol += loss / A > 3 + 1e-9
    print('(3b) two slices with c, c1 inside the supports: max ratio', round(worst, 4), 'violations', viol)

if __name__ == '__main__':
    _main()
