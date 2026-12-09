"""Round 1630 (R671): GENERAL NRP written out with explicit constants (response to audit run 132, R5 to R8).
(1) Bookkeeping of the free / fixed / inner split of the pair rows at every depth j of the chain v_1..v_d (R5):
    free rows = 3 original + eta(v_a v_(a+1)), eta(v_a v_(a+2)) for a < j; fixed rows eta(v_a v_b), b >= a + 3, a < j,
    each located at the single vertex v_b; inner rows eta(v_a v_b), j <= a < b; the partition is exact.
(2) Exact check of the union bound binom(m, k) <= 2^(H(k/m) m) used in the column count, all 1 <= k <= m <= 200.
(3) The explicit constant recursion of Section 18 for s = 6..12, q in {1, 1/2, 1/10}, and the lower bound
    log2(1/c_s) <= A (s - 5)^2 log2(d0) + (s - 5) log2(1/q) + B checked numerically."""
import math, itertools

def split(d, j):
    free, fixed, inner, lin = [], [], [], []
    for a, b in itertools.combinations(range(1, d + 1), 2):
        if a < j:
            (free if b <= a + 2 else fixed).append((a, b))
        elif a == j and b == j + 1:
            lin.append((a, b))
        else:
            inner.append((a, b))
    return free, fixed, inner, lin

def check_split():
    bad = 0
    for d in range(2, 11):
        for j in range(1, d):
            free, fixed, inner, lin = split(d, j)
            if len(free) + len(fixed) + len(inner) + len(lin) != d * (d - 1) // 2: bad += 1
            expect = sum(min(2, d - a) for a in range(1, j))
            if len(free) != expect: bad += 1
            if j <= d - 2 and len(free) + 3 != 2 * j + 1: bad += 1
            if any(b < a + 3 or a >= j for a, b in fixed): bad += 1
            if len(lin) != 1: bad += 1
    return bad

def H(x):
    return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)

def check_binom():
    bad = 0
    for m in range(1, 201):
        for k in range(1, m + 1):
            if math.log2(math.comb(m, k)) > H(k / m) * m + 1e-9: bad += 1
    return bad

def log_cprime(ly, lgcap):
    # log2 of c' with 3 c' = t, t log2(e/t) = y (sufficient: H(t) <= t log2(e/t) for t <= 1/2), capped by g/6
    L = ly
    for _ in range(200):
        L = ly - math.log2(math.log2(math.e) - L)
    return min(L - math.log2(3), lgcap - math.log2(6), math.log2(1 / 6))

def constants(s, q, a_s=0.5, g=0.5):
    d0 = s * (s - 1) // 2 - 2; d = s - 4
    lx = math.log2(min(q * a_s / 6, g / 8))
    for j in range(d - 2, 0, -1):
        lD = (2 * (j + 1) + 1) * math.log2(d0)
        lcp = log_cprime(lx - 1 - lD, math.log2(g))
        lx = min(math.log2(q / 2) + lcp, math.log2(g / 8))
    return d0, -lx

def _main():
    print('split bookkeeping failures (d <= 10, all depths):', check_split())
    print('binomial entropy bound failures (m <= 200):', check_binom())
    worst = 0
    for s in range(6, 13):
        for q in (1.0, 0.5, 0.1):
            d0, L = constants(s, q)
            bound = 4 * (s - 5) ** 2 * math.log2(d0) + 2 * (s - 5) * math.log2(1 / q) + 8 * (s - 5) * math.log2(s) + 4
            worst = max(worst, L / bound)
            print('s', s, 'q', q, 'd0', d0, 'log2(1/c_s) = %.1f' % L, 'bound %.1f' % bound)
    print('max ratio log2(1/c_s)/bound: %.3f' % worst)

if __name__ == '__main__':
    _main()
