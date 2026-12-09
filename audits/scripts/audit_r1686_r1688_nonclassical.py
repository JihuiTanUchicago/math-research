"""Audit run 141: Sections 553 to 555 (R726, R727, R728).
A. R686 / SPARSE-VDC for NON-CLASSICAL polynomials (the registry statement is for classical P; R726 uses it
   for values in 2^(-D) Z).  Exact, all subsets S, all directions:
     (A1) |bias_p e(P)|^(2^(D-2)) <= E_S E_h 2^(-rank B_h[S,S]/2)
     (A2) |bias_p e(P)|^(2^(D-1)) <= E_S bias(T; S^D)
   B_h[i,j] = T(h_1..h_(D-2), e_i, e_j), T = top derivative (symmetric, diagonal may be non-zero).
   Planted variant: coordinates of F forced to 1, S' = S - F.
B. Fourier over the factor (Step 4), with H extended by 0 off the range.
C. Base R728 (i): Delta(S) formula against brute force, and the size of the two terms of the split.
Usage: python3 audit_r1686_r1688_nonclassical.py   (about 1 minute)"""
import itertools, math, cmath, random
random.seed(141)

DENS = [0.5]
def rand_nc(N, D, top_only_classical=False):
    """table of 2^D * P(x) mod 2^D, P non-classical of degree <= D: sum c * prod_{i in A} x_i / 2^(k+1), |A| + k <= D."""
    M = 1 << D
    if DENS[0] < 0:
        A = random.randrange(1, 1 << N); c = random.randrange(1, M); B2 = random.randrange(1 << N)
        return [(c * bin(x & A).count('1') + (M // 2) * (bin(x & B2).count('1') // 2 % 2)) % M for x in range(1 << N)]
    terms = []
    for sz in range(1, D + 1):
        for A in itertools.combinations(range(N), sz):
            for k in range(0, D - sz + 1):
                if top_only_classical and k > 0: continue
                if random.random() < DENS[0]:
                    mask = sum(1 << i for i in A)
                    terms.append((mask, (M >> (k + 1)) * random.choice([1, 3, 5, 7])))
    tab = [0] * (1 << N)
    for x in range(1 << N):
        v = random.randrange(M) * 0
        for mask, c in terms:
            if x & mask == mask: v += c
        tab[x] = v % M
    return tab

def deriv(tab, h, M):
    return [(tab[x ^ h] - tab[x]) % M for x in range(len(tab))]

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def check_A(N, D, p, forced=0):
    M = 1 << D
    tab = rand_nc(N, D)
    # degree check: all (D+1)-fold derivatives vanish (sampled) and top derivative in {0, M/2}
    for _ in range(40):
        t = tab
        for _ in range(D + 1): t = deriv(t, random.randrange(1, 1 << N), M)
        assert not any(t)
    # B_h matrices for all h in (F2^N)^(D-2)
    def T_at(hs):
        t = tab
        for h in hs: t = deriv(t, h, M)
        assert all(v == t[0] for v in t) and t[0] in (0, M // 2)
        return 1 if t[0] else 0
    Bcache = {}
    def B(hs):
        if hs not in Bcache:
            t = tab
            for h in hs: t = deriv(t, h, M)
            rows = []
            for i in range(N):
                ti = deriv(t, 1 << i, M); r = 0
                for j in range(N):
                    v = (ti[1 << j] - ti[0]) % M
                    assert v in (0, M // 2)
                    if v: r |= 1 << j
                rows.append(r)
            Bcache[hs] = rows
        return Bcache[hs]
    q = 2 * p
    free = [i for i in range(N) if not forced >> i & 1]
    # bias with forced coordinates = 1, the rest p-biased
    bias = 0
    for bits in itertools.product((0, 1), repeat=len(free)):
        x = forced; w = 1.0
        for i, b in zip(free, bits):
            if b: x |= 1 << i; w *= p
            else: w *= 1 - p
        bias += w * cmath.exp(2j * math.pi * tab[x] / M)
    a = abs(bias)
    r1 = r2 = 0.0
    for bits in itertools.product((0, 1), repeat=len(free)):
        S = 0; w = 1.0
        for i, b in zip(free, bits):
            if b: S |= 1 << i; w *= q
            else: w *= 1 - q
        if w == 0: continue
        subs = [s for s in range(1 << N) if s & ~S == 0]
        e1 = e2 = 0.0
        for hs in itertools.product(subs, repeat=D - 2):
            rk = rank2([r & S for i, r in enumerate(B(hs)) if S >> i & 1])
            e1 += 2.0 ** (-rk / 2); e2 += 2.0 ** (-rk)
        n = len(subs) ** (D - 2)
        r1 += w * e1 / n; r2 += w * e2 / n
    nonalt = any(B(hs)[i] >> i & 1 for hs in list(Bcache)[:50] for i in range(N))
    return a ** (2 ** (D - 2)), r1, a ** (2 ** (D - 1)), r2, nonalt

def partA():
    cases = fails = nonalt = 0; worst1 = worst2 = 0.0
    byD = {}
    for (N, D, reps) in ((5, 2, 6), (5, 3, 6), (6, 3, 3), (4, 4, 6), (5, 4, 4)):
      for dens in (0.5, 0.15, 0.05, -1):
        DENS[0] = dens
        for p in (0.2, 0.35, 0.5):
            for forced in (0, 1, 3):
                for _ in range(reps):
                    l1, r1, l2, r2, na = check_A(N, D, p, forced)
                    cases += 1; nonalt += na
                    if l1 > r1 + 1e-12 or l2 > r2 + 1e-12: fails += 1; print('FAIL', N, D, p, forced, l1, r1, l2, r2)
                    if r1 > 0: worst1 = max(worst1, l1 / r1)
                    if r2 > 0: worst2 = max(worst2, l2 / r2)
                    byD[D] = max(byD.get(D, 0), l2 / r2)
    print('A: non-classical SPARSE-VDC / R686 chain: cases %d, failures %d, with non-alternating B %d, max ratio (A1) %.4f, (A2) %.4f' % (cases, fails, nonalt, worst1, worst2))
    print('   max ratio (A2) by degree:', {d: round(v, 4) for d, v in byD.items()}, '(density -1 = weight phases c |x_A| / 2^D)')

def partB():
    N = 5; worst = 0.0
    for _ in range(5):
        Q = [rand_nc(N, 3) for _ in range(2)]
        rng = set((Q[0][x], Q[1][x]) for x in range(1 << N))
        H = {v: cmath.exp(2j * math.pi * random.random()) for v in rng}
        hat = {}
        for a in itertools.product(range(8), repeat=2):
            hat[a] = sum(H[v] * cmath.exp(-2j * math.pi * (a[0] * v[0] + a[1] * v[1]) / 8) for v in rng) / 64
            assert abs(hat[a]) <= 1 + 1e-12
        for x in range(1 << N):
            s = sum(hat[a] * cmath.exp(2j * math.pi * (a[0] * Q[0][x] + a[1] * Q[1][x]) / 8) for a in hat)
            worst = max(worst, abs(s - H[(Q[0][x], Q[1][x])]))
    print('B: Fourier over the factor (H extended by 0), 5 factors, N = 5: max error %.2e' % worst)

def partC():
    # brute force Delta(S) at n = 5, k = 2, 3 against the formula
    n = 5; E = list(itertools.combinations(range(n), 2)); mm = 0
    for k in (2, 3):
        Ks = list(itertools.combinations(range(n), k))
        for p in (0.25, 0.5):
            for sz in (1, 2, 3, 4):
                for S in itertools.combinations(range(len(E)), sz):
                    f = 0.0
                    for K in Ks:
                        j = sum(1 for e in S if E[e][0] in K and E[e][1] in K)
                        f += (-1) ** j * (1 - 2 * p) ** (sz - j)
                    f = f / len(Ks) - (1 - 2 * p) ** sz
                    # brute force over graphs
                    b = 0.0
                    for K in Ks:
                        inK = [e for e in range(len(E)) if E[e][0] in K and E[e][1] in K]
                        # only edges of S matter
                        val = 1.0
                        for e in S: val *= -1.0 if e in inK else (1 - 2 * p)
                        b += val
                    b = b / len(Ks) - (1 - 2 * p) ** sz
                    if abs(f - b) > 1e-12: mm += 1
    print('C: Delta(S) formula, n = 5, k = 2, 3: mismatches', mm, '(the brute force factorizes over edges; a check of the algebra only)')
    # size of the two terms of the split in 555.1, p = 1/4
    p = 0.25
    for delta in (0.1, 0.2, 0.3, 0.4):
        for lg in (20, 40, 80):
            nn = 2.0 ** lg; k = nn ** delta; ck = k * (k - 1) / 2; cn = nn * (nn - 1) / 2
            for mult in (1, 2):
                m = mult * math.log(nn) / math.log(1 / (1 - 2 * p))
                t1 = 2 * (ck + m) * ck / cn; t2 = 2 * (1 - 2 * p) ** m
                print('   delta %.1f log2 n %d m = %d log n/log(1/(1-2p)): log_n(term1) = %.3f, log_n(term2) = %.3f, claimed exponent -(2 - 4 delta) = %.3f'
                      % (delta, lg, mult, math.log(t1) / math.log(nn), math.log(t2) / math.log(nn), -(2 - 4 * delta)))

if __name__ == '__main__':
    partB(); partC(); partA()
