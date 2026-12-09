"""Round 1617 (R659): proof of C1478 for single-slice forms T = z_c x^T M y.
f(r) = -log2(1/2 + 2^(-r-1)) = 1 - log2(1 + 2^(-r)); d_v = r - rank(M minus row v and column v).
Lemma facts checked on random matrices: (a) d_v <= 2; (b) d_v >= 1 implies v in Rc u Cc (row / column coloops);
(c) d_v = 2 implies v in Rc meet Cc; (d) |Rc|, |Cc| <= r.
Numeric facts checked for r = 1..60: (i) r (f(r) - f(r-1)) <= f(r); (ii) r (f(r) - f(max(r-2,0))) <= 2 f(r)."""
import random, math, sys
sys.path.insert(0, '.')
from r1594_apexfactor import rank2

def f(r): return 1 - math.log2(1 + 2.0 ** (-r))

def rk(M, rows, cols):
    out = []
    for i in rows:
        x = 0
        for t, j in enumerate(cols):
            x |= M[i][j] << t
        out.append(x)
    return rank2(out, len(cols))

def facts(rng):
    bad = [0, 0, 0, 0]; n = 0
    for _ in range(3000):
        N = rng.randint(2, 7); dens = rng.choice([0.15, 0.3, 0.5])
        M = [[1 if rng.random() < dens else 0 for _ in range(N)] for _ in range(N)]
        A = list(range(N)); r = rk(M, A, A)
        Rc = {v for v in A if rk(M, [u for u in A if u != v], A) < r}
        Cc = {v for v in A if rk(M, A, [u for u in A if u != v]) < r}
        for v in A:
            S = [u for u in A if u != v]
            d = r - rk(M, S, S); n += 1
            if d > 2: bad[0] += 1
            if d >= 1 and v not in (Rc | Cc): bad[1] += 1
            if d == 2 and v not in (Rc & Cc): bad[2] += 1
        if len(Rc) > r or len(Cc) > r: bad[3] += 1
    return bad, n

def numeric():
    worst1 = worst2 = 0.0; bad = 0
    for r in range(1, 61):
        lhs1 = r * (f(r) - f(r - 1)); lhs2 = r * (f(r) - f(max(r - 2, 0)))
        worst1 = max(worst1, lhs1 / f(r)); worst2 = max(worst2, lhs2 / (2 * f(r)))
        if lhs1 > f(r) + 1e-12 or lhs2 > 2 * f(r) + 1e-12: bad += 1
    return bad, worst1, worst2

if __name__ == '__main__':
    b, n = facts(random.Random(1617))
    print('coloop facts (a)-(d) violations', b, 'over', n, 'coordinates')
    bad, w1, w2 = numeric()
    print('numeric (i), (ii) violations for r = 1..60:', bad, '; max ratios', round(w1, 6), round(w2, 6), '(equality at r = 1 and r = 2)')
