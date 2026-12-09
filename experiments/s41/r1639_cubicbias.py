"""Round 1639 (R680): combined bound for cubics, exact check by full enumeration.
For a cubic P over F2 on N variables (multilinear, cubic part C plus any lower-degree part) with symmetric trilinear
form T (T[a][b][c] = 1 iff {a, b, c} is a monomial of C, a, b, c distinct), and p in (0, 1/2], q = 2p:
  |bias_p P|^4 <= E_S 2^(-arank_S(T)) <= 2^(-alpha^3 arank(T)),  alpha = log2(1/(1 - q/6)).
The first inequality is R623 (i) (audited), the second R679. Also checks the planted form used in Section 504:
arank(T restricted to coordinates outside a set E) >= arank(T) - 3 abs(E)."""
import random, itertools, math, sys
sys.path.insert(0, '.')
from r1638_onemode import bias

def cubic(N, rng, d3, d2):
    mons = [m for m in itertools.combinations(range(N), 3) if rng.random() < d3]
    low = [m for k in (0, 1, 2) for m in itertools.combinations(range(N), k) if rng.random() < d2]
    return mons, low

def biasp(mons, low, N, p):
    tot = 0.0
    for x in range(1 << N):
        w = 1.0; v = 0
        for i in range(N): w *= p if x >> i & 1 else 1 - p
        for m in mons + low:
            if all(x >> i & 1 for i in m): v ^= 1
        tot += w * (-1) ** v
    return tot

def tform(mons, N):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for m in mons:
        for a, b, c in itertools.permutations(m): T[a][b][c] = 1
    return T

def _main():
    rng = random.Random(1639); bad1 = bad2 = bad3 = 0; n = 0; tight = 9e9
    for N in (3, 4, 5):
        for t in range(12):
            mons, low = cubic(N, rng, [0.2, 0.4, 0.7][t % 3], 0.4)
            if not mons: continue
            T = tform(mons, N); full = list(range(N))
            b0 = bias(T, full, full, full); ark = -math.log2(b0)
            for p in (0.1, 0.25, 0.4, 0.5):
                q = 2 * p; al3 = (-math.log2(1 - q / 6)) ** 3
                bp = abs(biasp(mons, low, N, p)) ** 4
                ES = 0.0
                for k in range(N + 1):
                    for S in itertools.combinations(full, k):
                        ES += q ** k * (1 - q) ** (N - k) * bias(T, S, S, S)
                n += 1
                if bp > ES + 1e-12: bad1 += 1
                if ES > 2 ** (-al3 * ark) + 1e-12: bad2 += 1
            for k in range(1, N):
                for E in itertools.combinations(full, k):
                    R = [i for i in full if i not in E]
                    if -math.log2(bias(T, R, R, R)) < ark - 3 * k - 1e-9: bad3 += 1
    print('cases', n, 'R623 (i) failures', bad1, 'R679 failures', bad2, 'planted removal bound failures', bad3)

if __name__ == '__main__':
    _main()
