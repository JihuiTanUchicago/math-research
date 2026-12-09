"""Round 1646 (R687): planted large-arank side in degree D, exact check for quartics on the edges of K_4 (N = 6).
For each K (k = 2, 3): P_K = P with the edges of K set to 1, the other edges Bernoulli(p). Checks:
  (1) abs(bias P_K)^(2^(D-1)) <= E_S 2^(-arank_(S - E(K))(T))       (planted SPARSE-VDC + RESTRICTED-ARANK, R686)
  (2) E_K E_S 2^(-arank_(S - E(K))(T)) <= (E_K bias(T; U_K^D))^(a^D)  (R682 (i) in degree D, with R685)
  (3) monotonicity: bias(T; U^D) <= bias(T; R^D) for R inside U (all R, k = 2)
D = 4 (and D = 3 control), p in {0.2, 0.5}."""
import itertools, math, random, sys
sys.path.insert(0, '.')
from r1644_klinear import bias
from r1645_quartic import form

def edges(n):
    return list(itertools.combinations(range(n), 2))

def bias_fixed(mons, N, p, ones):
    free = [i for i in range(N) if i not in ones]; tot = 0.0
    for xm in range(1 << len(free)):
        x = 0; w = 1.0
        for j, i in enumerate(free):
            if xm >> j & 1: x |= 1 << i; w *= p
            else: w *= 1 - p
        for i in ones: x |= 1 << i
        v = 0
        for m in mons:
            if all(x >> i & 1 for i in m): v ^= 1
        tot += w * (-1) ** v
    return tot

def _main():
    rng = random.Random(1646); n = 4; E = edges(n); N = len(E); eid = {e: i for i, e in enumerate(E)}
    bad = [0, 0, 0]; cases = 0
    for D in (3, 4):
        for t in range(5):
            top = [m for m in itertools.combinations(range(N), D) if rng.random() < [0.3, 0.6, 0.9][t % 3]]
            low = [m for kk in range(D) for m in itertools.combinations(range(N), kk) if rng.random() < 0.25]
            if not top: continue
            T = form(top, N, D); full = list(range(N))
            sb = {S: bias(T, D, S) for s in range(N + 1) for S in itertools.combinations(full, s)}
            for k in (2, 3):
                Ks = list(itertools.combinations(range(n), k))
                EKs = [frozenset(eid[e] for e in itertools.combinations(K, 2)) for K in Ks]
                bU = sum(sb[tuple(i for i in full if i not in S0)] for S0 in EKs) / len(Ks)
                if k == 2:
                    for S0 in EKs:
                        U = [i for i in full if i not in S0]
                        for s in range(len(U) + 1):
                            for R in itertools.combinations(U, s):
                                if sb[tuple(U)] > sb[R] + 1e-12: bad[2] += 1
                for p in (0.2, 0.5):
                    q = 2 * p; a = -math.log2(1 - q / (2 * D)); tot = 0.0
                    for S0 in EKs:
                        U = [i for i in full if i not in S0]
                        e = sum(q ** s * (1 - q) ** (len(U) - s) * sb[S] for s in range(len(U) + 1) for S in itertools.combinations(U, s))
                        b = abs(bias_fixed(top + low, N, p, S0)) ** (2 ** (D - 1))
                        cases += 1
                        if b > e + 1e-12: bad[0] += 1
                        tot += e / len(Ks)
                    if tot > bU ** (a ** D) + 1e-12: bad[1] += 1
    print('per-K cases', cases, 'failures (1)', bad[0], '(2)', bad[1], 'monotonicity failures (3)', bad[2])

if __name__ == '__main__':
    _main()
