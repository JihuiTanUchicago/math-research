"""Round 1582: restricted analytic rank rates (R624).
(1) single monomial x1 x2 x3: a1 = arank of its symmetric trilinear form (exact).
(2) DIAGONAL-EXACT: for P = sum_(i<m) x_i y_i z_i (disjoint), E_S 2^(-arank_S) = (1 - q^3 + q^3 2^(-a1))^m;
    check exactly (enumerate S) for m = 2, 3.
(3) Monte Carlo of -log2 E_S 2^(-arank_S) / N for diagonal, random tripartite, product and
    code (trace) cubics at N = 12, q in {0.3, 0.5, 0.7, 1.0}."""
import itertools, random, math, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1561_private import slices
def par(x): return bin(x).count('1') & 1
def EH(P, N, S):
    """E_h 2^(-rank M_h[S,S]) = 2^(-arank_S) (R623 (i))."""
    Ba = slices(P, N)
    Sm = sum(1 << v for v in S)
    tot = 0.0
    for r in range(len(S) + 1):
        for hs in itertools.combinations(S, r):
            rows = []
            for u in S:
                x = 0
                for g in hs: x ^= Ba[g][u]
                rows.append(x & Sm)
            tot += 2.0 ** (-rank_big(rows))
    return tot / 2 ** len(S)
def _main():
    mono = [0b111]
    a1 = -math.log2(EH(mono, 3, [0, 1, 2]))
    print('(1) single monomial: 2^(-a1) = %.4f, a1 = %.4f' % (2 ** (-a1), a1))
    bad = 0
    for m in (2, 3):
        N = 3 * m
        P = [(1 << (3 * i)) | (1 << (3 * i + 1)) | (1 << (3 * i + 2)) for i in range(m)]
        for q in (0.3, 0.6):
            tot = 0.0
            for Smask in range(1 << N):
                S = [v for v in range(N) if Smask >> v & 1]
                w = q ** len(S) * (1 - q) ** (N - len(S))
                tot += w * EH(P, N, S)
            pred = (1 - q ** 3 + q ** 3 * 2 ** (-a1)) ** m
            if abs(tot - pred) > 1e-9: bad += 1; print('FAIL', m, q, tot, pred)
    print('(2) DIAGONAL-EXACT: failures', bad)
    rng = random.Random(1582)
    m = 4; N = 12
    X = list(range(4)); Y = list(range(4, 8)); Z = list(range(8, 12))
    fam = {}
    fam['diagonal'] = [(1 << X[i]) | (1 << Y[i]) | (1 << Z[i]) for i in range(m)]
    fam['random tripartite'] = [(1 << a) | (1 << b) | (1 << c) for a in X for b in Y for c in Z if rng.random() < 0.5]
    M1 = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]; M2 = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
    fam['product'] = [(1 << X[a]) | (1 << Y[b]) | (1 << Z[c]) for a in range(m) for b in range(m) for c in range(m) if M1[a][b] and M2[b][c]]
    from r1566_trace import mul, trace
    fam['trace (F_16, L = 4)'] = [(1 << X[i]) | (1 << Y[j]) | (1 << Z[k]) for i in range(m) for j in range(m) for k in range(m) if trace(mul(mul(1 << i, 1 << j, 4), 1 << k, 4), 4)]
    for name, P in fam.items():
        out = []
        for q in (0.3, 0.5, 0.7, 1.0):
            T = 60 if q < 1 else 1
            tot = 0.0
            for _ in range(T):
                S = [v for v in range(N) if rng.random() < q] if q < 1 else list(range(N))
                tot += EH(P, N, S)
            out.append('q=%.1f: %.3f' % (q, -math.log2(tot / T) / N))
        print('(3) %-22s -log2 E_S 2^(-arank_S) / N: %s' % (name, ', '.join(out)))
        sys.stdout.flush()


if __name__ == '__main__':
    _main()
