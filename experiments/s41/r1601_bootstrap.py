"""Round 1601 (R644). For trilinear T on F2^N: a(S) = arank of T restricted to S,
2^(-a(S)) = E_(x in F2^S) 2^(-rank T(x,.,.)[S,S]); f(q) = E_S 2^(-a(S)), S q-random; arank^(q) = -log2 f(q).
Checks: (1) tower identity f(q1 q2) = E_(S1 ~ q1) f_(T|S1)(q2); (2) DELETION: a(S) >= a([N]) - 3 |N - S|;
(3) monotonicity a(S) <= a(S1) for S in S1; (4) empirical min ratio arank^(q)/arank at q0 and q0^2."""
import random, math, itertools, sys
sys.path.insert(0, '.')
from r1594_apexfactor import rank2

def arank_S(T, N, S):
    S = list(S); k = len(S)
    if k == 0: return 0.0
    tot = 0.0
    for xm in range(1 << k):
        rows = []
        for i in S:
            r = 0
            for jj, j in enumerate(S):
                s = 0
                for t, a in enumerate(S):
                    if xm >> t & 1: s ^= T[a][i][j]
                r |= s << jj
            rows.append(r)
        tot += 2.0 ** (-rank2(rows, k))
    return -math.log2(tot / (1 << k))

def table(T, N):
    return {mask: arank_S(T, N, [v for v in range(N) if mask >> v & 1]) for mask in range(1 << N)}

def f(tab, N, q, within=None):
    full = (1 << N) - 1 if within is None else within
    tot = 0.0
    for mask in range(1 << N):
        if mask & ~full: continue
        k = bin(mask).count('1'); K = bin(full).count('1')
        tot += q ** k * (1 - q) ** (K - k) * 2.0 ** (-tab[mask])
    return tot

def rand_T(N, rng, dens):
    return [[[1 if rng.random() < dens else 0 for _ in range(N)] for _ in range(N)] for _ in range(N)]

def _main():
    rng = random.Random(1601)
    bad1 = bad2 = bad3 = 0; cases = 0
    ratios = {0.9: [], 0.81: [], 0.5: [], 0.25: []}
    for t in range(60):
        N = rng.choice([4, 5, 6]); T = rand_T(N, rng, rng.choice([0.1, 0.25, 0.5]))
        tab = table(T, N); full = (1 << N) - 1; A = tab[full]
        cases += 1
        for q1, q2 in ((0.9, 0.9), (0.7, 0.5)):
            lhs = f(tab, N, q1 * q2)
            rhs = sum(q1 ** bin(m).count('1') * (1 - q1) ** (N - bin(m).count('1')) * f(tab, N, q2, m) for m in range(1 << N))
            if abs(lhs - rhs) > 1e-12: bad1 += 1
        for m in range(1 << N):
            if tab[m] < A - 3 * (N - bin(m).count('1')) - 1e-9: bad2 += 1
            for m1 in range(1 << N):
                if m & ~m1 == 0 and tab[m] > tab[m1] + 1e-9: bad3 += 1
        if A > 0.5:
            for q in ratios: ratios[q].append(-math.log2(f(tab, N, q)) / A)
    print('cases', cases, 'tower failures', bad1, 'deletion failures', bad2, 'monotonicity failures', bad3)
    for q in ratios:
        print('q', q, 'min ratio arank^(q)/arank', round(min(ratios[q]), 4))
    print('bootstrap prediction c(0.81) >= c(0.9)^2 =', round(min(ratios[0.9]) ** 2, 4))

if __name__ == '__main__':
    _main()
