"""Round 1628 (R669): C1478 on the symmetric trilinear forms of cubic polynomials (the class C1458 needs).
For a cubic P = sum over 3-sets {a,b,c} of c_abc x_a x_b x_c over F2, T(x,y,z) = sum over monomials and the 6
permutations of x_a y_b z_c. Delta(T) = sum over v of (a([N]) - a([N] - v)) / a([N]); C1478 says Delta <= 3.
Random cubics N = 4..7 and hill climbing on the monomial set; exact analytic ranks."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1601_bootstrap import arank_S

def T_of(mons, N):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for (a, b, c) in mons:
        for (i, j, k) in itertools.permutations((a, b, c)):
            T[i][j][k] ^= 1
    return T

def delta(mons, N):
    T = T_of(mons, N); A = arank_S(T, N, range(N))
    if A < 1e-9: return None, A
    return sum(A - arank_S(T, N, [u for u in range(N) if u != v]) for v in range(N)) / A, A

def _main():
    rng = random.Random(1628); best = 0.0; bestm = None; n = 0; viol = 0
    for N, starts, iters in ((4, 20, 40), (5, 20, 40), (6, 12, 30), (7, 6, 12)):
        triples = list(itertools.combinations(range(N), 3)); bN = 0.0
        for _ in range(starts):
            mons = set(rng.sample(triples, rng.randint(1, min(6, len(triples)))))
            d, A = delta(mons, N)
            if d is None: continue
            n += 1; viol += d > 3 + 1e-9
            for _ in range(iters):
                t = rng.choice(triples); mons ^= {t}
                d2, A2 = delta(mons, N)
                if d2 is not None and d2 >= d: d = d2
                else: mons ^= {t}
                if d2 is not None:
                    n += 1; viol += d2 > 3 + 1e-9
            bN = max(bN, d)
            if d > best: best, bestm = d, (N, sorted(mons))
        print('N', N, 'max Delta found', round(bN, 4))
    print('evaluations', n, 'violations of C1478', viol, '; overall max', round(best, 4), 'at', bestm)

if __name__ == '__main__':
    _main()
