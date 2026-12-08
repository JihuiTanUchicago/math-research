#!/usr/bin/env python3
"""Audit run 122: Sections 412 to 418 of MILESTONE_B_FILTERS_CLAUDE.md (R590 to R596).
Independent exact checks on small instances (standard library only).
Polynomials over F2 are sets of bitmask monomials; truth tables by the subset transform.
Reusable: tt() truth table, restricted_sums() = sum of (-1)^f over all subcubes {x <= S},
rank2(), subspaces(m, d), slices()."""
import random, itertools, math
random.seed(122)

def tt(mons, n):
    f = [0] * (1 << n)
    for m in mons: f[m] ^= 1
    for i in range(n):
        b = 1 << i
        for x in range(1 << n):
            if x & b: f[x] ^= f[x ^ b]
    return f

def bias_unif(f): return sum(1 - 2 * v for v in f) / len(f)

def bias_p(f, n, p):
    return sum((1 - 2 * f[x]) * p ** bin(x).count('1') * (1 - p) ** (n - bin(x).count('1')) for x in range(1 << n))

def restricted_sums(f, n):
    g = [1 - 2 * v for v in f]
    for i in range(n):
        b = 1 << i
        for x in range(1 << n):
            if x & b: g[x] += g[x ^ b]
    return g  # g[S] = sum over x <= S of (-1)^f(x)

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r

def rand_poly(n, dens3, dens2=0.3, dens1=0.3, coords=None):
    coords = list(range(n)) if coords is None else coords
    s = set()
    for d, de in ((3, dens3), (2, dens2), (1, dens1)):
        for t in itertools.combinations(coords, d):
            if random.random() < de: s.add(sum(1 << i for i in t))
    return s

def slices(mons, A, Y):
    """C[a] = rows (bitmask over all coordinates) of the Y x Y link of a."""
    C = {}
    for a in A:
        rows = {u: 0 for u in Y}
        for m in mons:
            if bin(m).count('1') == 3 and m >> a & 1:
                rest = [i for i in Y if m >> i & 1]
                if len(rest) == 2:
                    u, v = rest; rows[u] ^= 1 << v; rows[v] ^= 1 << u
        C[a] = rows
    return C

def Mc_rank(C, cset, Ysub):
    mask = sum(1 << u for u in Ysub)
    rows = []
    for u in Ysub:
        r = 0
        for a in cset: r ^= C[a][u]
        rows.append(r & mask)
    return rank2(rows)

def subspaces(m, d):
    out = set()
    vecs = range(1, 1 << m)
    for basis in itertools.combinations(vecs, d):
        sp = {0}
        for b in basis: sp |= {x ^ b for x in sp}
        if len(sp) == 1 << d: out.add(frozenset(sp))
    return out if d else {frozenset({0})}

def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]

# ---- X1: R3-CORR
bad = 0
for trial in range(200):
    n, c = 6, 3
    G = [tt(rand_poly(n, 0, 0.4, 0.4), n) for _ in range(c)]
    Phi = [random.randint(0, 1) for _ in range(1 << c)]
    F = [Phi[sum(G[i][x] << i for i in range(c))] for x in range(1 << n)]
    best = 0
    for a in range(1 << c):
        h = [F[x] ^ (sum(G[i][x] for i in range(c) if a >> i & 1) & 1) for x in range(1 << n)]
        best = max(best, abs(bias_unif(h)))
    if best < 2 ** (-c / 2) - 1e-12: bad += 1
print("X1 R3-CORR: 200 random (Phi, G), c = 3, n = 6: violations", bad)

# ---- X2: PIVOT-SUM (uniform bound with random and adversarial quadratics)
bad = 0; worst = 0
for trial in range(60):
    nA, nY = 3, 6; n = nA + nY
    A = list(range(nA)); Y = list(range(nA, n))
    P = set()
    for a in A:
        for u, v in itertools.combinations(Y, 2):
            if random.random() < 0.5: P.add(1 << a | 1 << u | 1 << v)
    C = slices(P, A, Y)
    rmin = min(Mc_rank(C, bits(c), Y) for c in range(1, 1 << nA))
    bound = 2 ** (-nA / 2) + 2 ** (-rmin / 2)
    for t in range(40):
        q1 = rand_poly(n, 0, random.choice([0.1, 0.3, 0.6]), 0.5)
        b = abs(bias_unif(tt(P ^ q1, n)))
        worst = max(worst, b / bound)
        if b > bound + 1e-12: bad += 1
print("X2 PIVOT-SUM: 60 pivot sums x 40 quadratics: violations", bad, "max ratio bias/bound %.3f" % worst)

# ---- X3: GENERAL-PIVOT with q1 (general cubic, multi-pivot monomials, pure-Y cubic terms)
bad = 0; worst = 0; cnt = 0
for trial in range(120):
    nA, nY = 4, 5; n = nA + nY
    A = list(range(nA)); Y = list(range(nA, n))
    F = set()
    for t in itertools.combinations(range(n), 3):
        k = sum(1 for i in t if i < nA)
        de = {0: 0.4, 1: 0.5, 2: 0.06, 3: 0.05}[k]
        if random.random() < de: F.add(sum(1 << i for i in t))
    F |= rand_poly(n, 0, 0.05, 0.3)
    B = {a for a in A if any(m >> a & 1 and bin(m & ((1 << nA) - 1)).count('1') >= 2 for m in F)}
    A2 = [a for a in A if a not in B]; m = len(A2)
    if m == 0: continue
    C = slices(F, A2, Y)
    w = {c: 2 ** (-Mc_rank(C, [A2[i] for i in bits(c)], Y) / 2) for c in range(1 << m)}
    for t in range(6):
        q1 = rand_poly(n, 0, random.choice([0.15, 0.5]), 0.5)
        rows = [0] * m
        for mon in q1:
            ii = [i for i in range(m) if mon >> A2[i] & 1]
            if bin(mon).count('1') == 2 and len(ii) == 2:
                rows[ii[0]] ^= 1 << ii[1]; rows[ii[1]] ^= 1 << ii[0]
        s = rank2(rows) // 2
        bound = max(2 ** (-s) * sum(w[c] for c in V) / len(V) for V in subspaces(m, m - 2 * s))
        b = abs(bias_unif(tt(F ^ q1, n))); cnt += 1
        worst = max(worst, b / bound)
        if b > bound + 1e-12: bad += 1
print("X3 GENERAL-PIVOT: %d (F, q1) pairs: violations %d, max ratio %.3f" % (cnt, bad, worst))

# ---- X4: WEIGHT-AVERAGE, all subspaces of F2^5
bad = 0
for d in range(0, 6):
    for V in subspaces(5, d) if d <= 3 else list(subspaces(5, d)):
        for lam in (0.0, 0.3, 0.5, 0.9):
            if sum(lam ** bin(c).count('1') for c in V) / len(V) > ((1 + lam) / 2) ** d + 1e-12: bad += 1
print("X4 WEIGHT-AVERAGE: all subspaces of F2^5, 4 values of lambda: violations", bad)

# ---- X5: PIVOT-BIAS exact (and the per-S inequality; and the coupling identity p = q/2)
bad = bad2 = 0; worst = 0; cid = 0
for trial in range(25):
    nA, nY = 4, 5; n = nA + nY
    A = list(range(nA)); Y = list(range(nA, n)); Amask = (1 << nA) - 1
    P = set()
    for t in itertools.combinations(range(n), 3):
        k = sum(1 for i in t if i < nA)
        if random.random() < {0: 0.3, 1: 0.5, 2: 0.08, 3: 0.05}[k]: P.add(sum(1 << i for i in t))
    P |= rand_poly(n, 0, 0.05, 0.2)
    f = tt(P, n); G = restricted_sums(f, n); C = slices(P, A, Y)
    def A2of(SA):
        return [a for a in bits(SA) if not any(mon >> a & 1 and bin(mon & SA).count('1') >= 2 for mon in P)]
    for q in (0.27, 0.6, 1.0):
        lhs = bias_p(f, n, q / 2)
        coup = sum(q ** bin(S).count('1') * (1 - q) ** (n - bin(S).count('1')) * G[S] / (1 << bin(S).count('1')) for S in range(1 << n))
        cid = max(cid, abs(lhs - coup))
        rhs = 0
        for SA in range(1 << nA):
            a2 = A2of(SA); mm = len(a2)
            avg = sum((1 - q * q / 2) ** (Mc_rank(C, [a2[i] for i in bits(c)], Y) / 2) for c in range(1 << mm)) / (1 << mm)
            rhs += q ** bin(SA).count('1') * (1 - q) ** (nA - bin(SA).count('1')) * avg
        worst = max(worst, abs(lhs) / rhs)
        if abs(lhs) > rhs + 1e-12: bad += 1
    for S in range(1 << n):                       # per-S inequality before MIXED-PIVOT
        a2 = A2of(S & Amask); mm = len(a2); Ys = [u for u in Y if S >> u & 1]
        avg = sum(2 ** (-Mc_rank(C, [a2[i] for i in bits(c)], Ys) / 2) for c in range(1 << mm)) / (1 << mm)
        if abs(G[S]) / (1 << bin(S).count('1')) > avg + 1e-12: bad2 += 1
print("X5 PIVOT-BIAS: 25 cubics x 3 q: violations %d, max ratio %.3f; per-S violations %d; coupling identity error %.1e" % (bad, worst, bad2, cid))

# ---- X6: corollary of 414.2: E lambda^|A2(S)| is not exp(-Omega(E|A2(S)|)) (hub pivot)
q = 0.27; gam = 1; lam = (1 + (1 - q * q / 2) ** gam) / 2
for nA in (100, 1000, 10000):
    # pivots a_1..a_nA and a hub h; every a_i shares one monomial x_(a_i) x_h y_i with h
    EA2 = (1 - q) * q * nA + q * (1 - q) ** nA
    val = q * 1.0 + (1 - q) * (1 - q + q * lam) ** nA      # hub in S: only h could survive, and it does not
    print("X6 hub: |A| = %d, E|A2| = %.1f, E lam^|A2| = %.4f (>= q = %.2f), exp(-(1-lam) E|A2|) = %.2e; independent set: (1-q(1-lam))^|A'| = %.2e"
          % (nA + 1, EA2, val, q, math.exp(-(1 - lam) * EA2), (1 - q * (1 - lam)) ** nA))

# ---- X7: constants of 416.2 and 418.3
p = math.exp(-2); q = 2 * p; lam2 = 1 - q * q + q * q * 2 ** -0.5; qp = p / (1 - p)
print("X7 constants: p = %.5f q = %.5f lambda2 = %.5f t = %.2f kappa1 = %.5f" % (p, q, lam2, math.log(2) / math.log(1 / lam2), math.log2(1 / (1 - qp * qp / 2)) / 2))

# ---- X8: PIVOT-KL-TRI identity and bipartite PIVOT-BIAS; box inequality |bias P|^8 <= bias(rainbow)
bad = bad8 = badp = 0; err = 0; worst8 = 0
for trial in range(40):
    n = 9
    col = [random.randrange(3) for _ in range(n)]
    P = rand_poly(n, random.choice([0.15, 0.4]), 0.2, 0.3)
    rb = {m for m in P if bin(m).count('1') == 3 and len({col[i] for i in bits(m)}) == 3}
    A = [i for i in range(n) if col[i] == 0]; Y1 = [i for i in range(n) if col[i] == 1]; Y2 = [i for i in range(n) if col[i] == 2]
    def brank(cset, y1, y2):
        rows = {u: 0 for u in y1}
        for m in rb:
            a = [i for i in bits(m) if col[i] == 0][0]; u = [i for i in bits(m) if col[i] == 1][0]; v = [i for i in bits(m) if col[i] == 2][0]
            if a in cset and u in rows and v in y2: rows[u] ^= 1 << v
        return rank2(rows.values())
    brb = bias_unif(tt(rb, n))
    ec = sum(2.0 ** (-brank([A[i] for i in bits(c)], Y1, Y2)) for c in range(1 << len(A))) / (1 << len(A))
    err = max(err, abs(brb - ec))
    f = tt(P, n); b = abs(bias_unif(f))
    worst8 = max(worst8, b ** 8 / brb)
    if b ** 8 > brb + 1e-12: bad8 += 1
    # p-biased form: |bias_p P| <= E_S bias(rainbow restricted to S)^(1/8)
    G = restricted_sums(f, n); Gr = restricted_sums(tt(rb, n), n)
    for q in (0.27, 0.7):
        lhs = abs(bias_p(f, n, q / 2))
        rhs = sum(q ** bin(S).count('1') * (1 - q) ** (n - bin(S).count('1')) * max(Gr[S] / (1 << bin(S).count('1')), 0) ** 0.125 for S in range(1 << n))
        if lhs > rhs + 1e-12: badp += 1
    if min(Gr[S] for S in range(1 << n)) < 0: bad += 1
print("X8 tripartite identity max error %.1e; box inequality |bias P|^8 <= bias(P_rainbow): violations %d (max ratio %.2e); p-biased form violations %d; negative rainbow bias %d" % (err, bad8, worst8, badp, bad))

# ---- X9: INVERSE-COMPARE, own instances
worst = -1
for trial in range(12):
    D, T = 6, 5
    Tn = [[[random.random() < 0.25 for _ in range(T)] for _ in range(T)] for _ in range(D)]
    for rho in (0.05, 0.135, 0.3, 0.45):
        lam = 1 - 2 * rho; Lr = 0; L0 = 0
        for x in range(1 << T):
            for y in range(1 << T):
                w = sum(1 for g in range(D) if sum(Tn[g][i][j] for i in bits(x) for j in bits(y)) & 1)
                Lr += lam ** w if (lam > 0 or w == 0) else 0; L0 += (w == 0)
        Lr /= 4 ** T; L0 /= 4 ** T
        worst = max(worst, Lr - L0 ** math.log2(1 / (1 - rho)))
print("X9 INVERSE-COMPARE: max of Lambda_rho - Lambda_half^kappa over 48 cases: %.2e (must be <= 0)" % worst)

# ---- X10: C1436 on dense cubics: the pivot set A2 is empty with high probability
for N, dens in ((30, 0.5), (60, 0.5), (60, 0.05)):
    mons = [t for t in itertools.combinations(range(N), 3) if random.random() < dens]
    empty = 0; tot = 0; trials = 60
    for tr in range(trials):
        col = [random.randrange(3) for _ in range(N)]
        Bset = set()
        for t in mons:
            piv = [i for i in t if col[i] == 0]
            if len(piv) >= 2: Bset.update(piv)
        a2 = [i for i in range(N) if col[i] == 0 and i not in Bset]
        empty += (len(a2) == 0); tot += len(a2)
    print("X10 dense random cubic N = %d, density %.2f: A2 empty in %d of %d colourings (mean |V_i - B| = %.2f)" % (N, dens, empty, trials, tot / trials))

# ---- X11: C1433 on m disjoint monomials padded with free coordinates
q = 0.27
for m in (20, 40):
    # A2 contains t pivots among the x_i; E_c (1 - q^2/2)^(rank/2) = ((1 + (1 - q^2/2))/2)^t >= (1 - q^2/4)^m, independent of N
    print("X11 disjoint monomials m = %d: pivot functional >= %.4f for every pivot set, for every N; r3 >= %.1f (414.1)" % (m, (1 - q * q / 4) ** m, 2 * m * math.log2(4 / 3) - 2))
