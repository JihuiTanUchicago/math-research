#!/usr/bin/env python3
"""Audit run 140: R720 (symmetric quartic, J4, Lucas), R721 (i) (U4 identity), R723 (i), (ii).
Independent code. Phases are value tables mod 16 (P = table / 16 in R/Z) on F2^N.
Non-classical polynomial of degree <= 4: sum over S of c_S prod_{i in S} |x_i| / 16 with 2^(|S|-1) | c_S, |S| <= 4.
"""
import itertools, math, cmath, random
random.seed(140)
def table(N, coef):
    return [sum(c for S, c in coef.items() if S & x == S) % 16 for x in range(1 << N)]
def rand_quartic(N):
    coef = {}
    for S in range(1, 1 << N):
        s = bin(S).count("1")
        if s <= 4: coef[S] = (random.randrange(16) >> (s - 1)) << (s - 1)
    return table(N, coef)
def diff(tab, hs, x=0):
    tot = 0
    for m in range(1 << len(hs)):
        y = x
        for i, h in enumerate(hs):
            if m >> i & 1: y ^= h
        tot += (-1) ** (len(hs) - bin(m).count("1")) * tab[y]
    return tot % 16
def rank(rows, N):
    rows = list(rows); r = 0
    for b in range(N):
        p = next((i for i in range(r, len(rows)) if rows[i] >> b & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> b & 1: rows[i] ^= rows[r]
        r += 1
    return r
def Tbasis(tab, N):
    T = {}
    for idx in itertools.product(range(N), repeat=4):
        v = diff(tab, [1 << i for i in idx]); assert v in (0, 8); T[idx] = v // 8
    return T
def Teval(T, N, hs):
    return sum(T[idx] for idx in itertools.product(range(N), repeat=4) if all(hs[q] >> idx[q] & 1 for q in range(4))) & 1
def bias_T(T, N, h1=None):
    """Pr[T(h1,h2,h3,.) = 0] = E 2^(-rank of the matrix T(h1,h2,.,.)) ; if h1 given, bias of the 3-form T(h1,.,.,.)"""
    tot = 0.0
    H1 = range(1 << N) if h1 is None else [h1]
    for a in H1:
        # 3-tensor T(a,.,.,.)
        T3 = [[[sum(T[(i, b, c, e)] for i in range(N) if a >> i & 1) & 1 for e in range(N)] for c in range(N)] for b in range(N)]
        for h2 in range(1 << N):
            rows = []
            for c in range(N):
                rows.append(sum((sum(T3[b][c][e] for b in range(N) if h2 >> b & 1) & 1) << e for e in range(N)))
            tot += 2.0 ** (-rank(rows, N))
    return tot / (len(H1) << N)
def wht(v):
    v = list(v); n = len(v); h = 1
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                a, b = v[j], v[j + h]; v[j], v[j + h] = a + b, a - b
        h *= 2
    return v
W = [cmath.exp(2j * math.pi * k / 16) for k in range(16)]
def u4_16(tab, N):
    """||e(P)||_U4^16 = E_{h1,h2} ||D_h1 D_h2 f||_U2^4, U2^4 = sum |fhat|^4 (multiplicative derivative)"""
    n = 1 << N; tot = 0.0
    for h1 in range(n):
        for h2 in range(n):
            g = [W[(tab[x ^ h1 ^ h2] - tab[x ^ h1] - tab[x ^ h2] + tab[x]) % 16] for x in range(n)]
            tot += sum(abs(c / n) ** 4 for c in wht(g))
    return tot / n / n

# A. R720
for N in (5, 6, 7):
    sig = [8 * (math.comb(bin(x).count("1"), 4) % 2) for x in range(1 << N)]     # sigma_4 / 2 in sixteenths
    T = Tbasis(sig, N)
    mism = sum(T[idx] != (len(set(idx)) == 4) for idx in T)
    # inclusion-exclusion over the 10 partitions with blocks of size <= 2, as multilinear forms on random arguments
    ones = (1 << N) - 1
    par = lambda v: bin(v).count("1") & 1
    def rhs(h):
        l = [par(v) for v in h]
        tot = l[0] * l[1] * l[2] * l[3]
        for (a, b) in itertools.combinations(range(4), 2):
            c, e = [q for q in range(4) if q not in (a, b)]
            tot += par(h[a] & h[b]) * l[c] * l[e]
        for (a, b, c, e) in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
            tot += par(h[a] & h[b]) * par(h[c] & h[e])
        return tot & 1
    mi = 0; ml = 0; alt = 0
    for _ in range(3000):
        h = [random.randrange(1 << N) for _ in range(4)]
        v = diff(sig, h, random.randrange(1 << N)) // 8
        mi += v != rhs(h); ml += v != Teval(T, N, h)
        h2 = [h[0], h[0], h[2], h[3]]; alt += diff(sig, h2) != 0
    print("A: N = %d: J4 mismatches on basis %d (of %d); 10-term formula mismatches %d, multilinearity mismatches %d, alternating failures %d (3000 random each)" % (N, mism, len(T), mi, ml, alt))
print("A: Lucas: C(w,4) mod 2 = bit 2 of w for w < 4096:", all(math.comb(w, 4) % 2 == (w >> 2 & 1) for w in range(4096)))
# degree of |x|/8 : fourth derivative zero, third derivative nonzero
N = 5; w8 = [2 * bin(x).count("1") % 16 for x in range(1 << N)]
print("A: |x|/8: all 4th differences 0:", all(diff(w8, h, x) == 0 for h in itertools.product(range(1, 1 << N), repeat=4) for x in (0, 7)) if False else
      all(diff(w8, [random.randrange(1 << N) for _ in range(4)], random.randrange(1 << N)) == 0 for _ in range(20000)),
      "; third difference D_e1^3 nonzero:", diff(w8, [1, 1, 1]) != 0)

# B. R721 (i) and R723
for N in (4, 5, 6):
    cases = [("sigma_4/2", [8 * (math.comb(bin(x).count("1"), 4) % 2) for x in range(1 << N)])]
    cases += [("random #%d" % i, rand_quartic(N)) for i in range(3 if N < 6 else 2)]
    for name, tab in cases:
        T = Tbasis(tab, N)
        # constancy in x and multilinearity of the 4th difference
        bad = 0
        for _ in range(2000):
            h = [random.randrange(1 << N) for _ in range(4)]
            bad += diff(tab, h, random.randrange(1 << N)) != 8 * Teval(T, N, h)
        u = u4_16(tab, N); b = bias_T(T, N)
        # R723 (ii): averaging over the first argument and the Markov bound
        bh = [bias_T(T, N, h) for h in range(1 << N)]
        avg = sum(bh) / len(bh); frac = sum(1 for v in bh if v >= b / 2) / len(bh)
        # R723 (i): third difference of D_h P equals T(h,.,.,.)
        m3 = 0
        for _ in range(500):
            h = random.randrange(1 << N); k = [random.randrange(1 << N) for _ in range(3)]
            Dh = [(tab[x ^ h] - tab[x]) % 16 for x in range(1 << N)]
            m3 += diff(Dh, k, random.randrange(1 << N)) != 8 * Teval(T, N, [h] + k)
        print("B: N = %d %-10s 4th difference != T: %d; U4^16 = %.6f, bias(T) = %.6f, diff %.1e; E_h bias(T(h,...)) - bias = %.1e; fraction of h with bias >= b/2: %.3f >= b/2 = %.3f: %s; R723 (i) mismatches %d"
              % (N, name, bad, u, b, abs(u - b), abs(avg - b), frac, b / 2, frac >= b / 2, m3))
