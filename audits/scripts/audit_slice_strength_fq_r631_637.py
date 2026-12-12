#!/usr/bin/env python3
"""Audit run 169: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 940 to 1011 (rounds 631 to 637: F054, R130 to R134).
Standard library only.  python3 audits/scripts/audit_slice_strength_fq_r631_637.py
t1: round 631 lemma tau(H x H') >= max(tau nu', nu tau') on random 3-partite hypergraphs (exact tau, nu by
    branching); how often tau(H^2) differs from tau^2.
t2: R130 (b): choice of m and z; ceil((1-eps) n) = m + t + 1; size of m, z.
t3: R104 / R131 (b): exact stratum formula for |Z(F_q)| of the R100 graph tensor against brute force (q = 2, 3, 5),
    the two-sided bound of R104, and the decision 'AR(S) >= m + t + 1/2 iff VC >= t + 1' in exact integer
    arithmetic at q = 2^(4 (n12 + m)).
t4: R131 (a): exact E[bias] for n = 2, q = 2 over all 256 tensors.
t5: R133: E[bias over F_Q] by the formula Q^(-2n) sum q^(-n t(x,y)) for q = 2 and (n, j) = (2,2), (3,2), (3,3),
    (4,2); brute force over all 256 tensors for (2,2); the Cauchy-Davenport inequality for all pairs of subspaces
    of F_4, F_8, F_32 over F_2.
t6: R134 reduction lemma, small instance over F_2 closure replaced by a point count over F_4, F_8 is NOT done;
    only the arithmetic 'strata r > r0 contribute < n + eps n' is checked."""
import itertools, random, math
from fractions import Fraction

# ---------- t1 ----------
def tau(edges):
    """minimum hitting set, edges = list of frozensets, by branching on a smallest edge"""
    best = [10 ** 9]
    def rec(E, k):
        if k >= best[0]: return
        if not E:
            best[0] = k; return
        e = min(E, key=len)
        for v in e:
            rec([f for f in E if v not in f], k + 1)
    # lower bound pruning by a greedy matching
    rec(list(edges), 0)
    return best[0]

def tau_bounded(edges, ub):
    best = [ub + 1]
    def greedy_matching(E):
        used = set(); c = 0
        for f in E:
            if not (f & used):
                used |= f; c += 1
        return c
    def rec(E, k):
        if not E:
            best[0] = min(best[0], k); return
        if k + greedy_matching(E) >= best[0]: return
        e = min(E, key=lambda f: -sum(1 for g in E if g & f))
        for v in e:
            rec([f for f in E if v not in f], k + 1)
    rec(list(edges), 0)
    return best[0]

def nu(edges):
    best = [0]
    E = list(edges)
    def rec(i, used, k):
        if k + (len(E) - i) <= best[0]: return
        if i == len(E):
            best[0] = max(best[0], k); return
        if not (E[i] & used):
            rec(i + 1, used | E[i], k + 1)
        rec(i + 1, used, k)
    rec(0, frozenset(), 0)
    return best[0]

def rand_h(rng, size, ne):
    S = set()
    while len(S) < ne:
        S.add(tuple(rng.randrange(size) for _ in range(3)))
    return sorted(S)

def as_sets(E):
    return [frozenset((f, e[f]) for f in range(3)) for e in E]

def product(E1, E2):
    return [tuple((a[f], b[f]) for f in range(3)) for a in E1 for b in E2]

def t1():
    rng = random.Random(631)
    viol = 0; gt = 0; lt = 0; eq = 0; npairs = 0; ex = None
    for trial in range(60):
        H1 = rand_h(rng, 3, rng.randint(3, 7)); H2 = rand_h(rng, 3, rng.randint(3, 7))
        t1_, n1 = tau(as_sets(H1)), nu(as_sets(H1))
        t2_, n2 = tau(as_sets(H2)), nu(as_sets(H2))
        tp = tau_bounded(as_sets(product(H1, H2)), t1_ * t2_ + 9)
        npairs += 1
        if tp < max(t1_ * n2, n1 * t2_): viol += 1
        ts = tau_bounded(as_sets(product(H1, H1)), 3 * t1_ * t1_)
        if ts < t1_ * n1: viol += 1
        if ts > t1_ * t1_:
            gt += 1
            if ex is None or ts * ex[1] ** 2 > ex[2] * t1_ ** 2: ex = (H1, t1_, ts, n1)
        elif ts < t1_ * t1_: lt += 1
        else: eq += 1
    print("t1: %d pairs and %d squares: violations of the lemma %d; tau(H^2) > tau^2: %d, < tau^2: %d, = : %d"
          % (npairs, npairs, viol, gt, lt, eq))
    if ex: print("t1: example tau = %d, nu = %d, tau(H^2) = %d, edges %s" % (ex[1], ex[3], ex[2], ex[0]))
    assert viol == 0

# ---------- t2 ----------
def choose_m_z(n0, t, eps):
    c = lambda N: math.ceil((1 - eps) * N)
    m = 0
    while m + t + 1 < c(n0 + m): m += 1
    z = 0
    while c(n0 + m + z) < m + t + 1: z += 1
    return m, z

def t2():
    worst_m = 0; worst_z = 0; cnt = 0
    for eps in (Fraction(1, 2), Fraction(1, 5), Fraction(1, 10), Fraction(9, 10), Fraction(1, 100), Fraction(3, 7)):
        for n0 in range(1, 41):
            for t in range(0, n0 + 1):
                m, z = choose_m_z(n0, t, eps); n = n0 + m + z
                assert math.ceil((1 - eps) * n) == m + t + 1
                worst_m = max(worst_m, Fraction(m) * eps / n0)
                worst_z = max(worst_z, Fraction(z) * (1 - eps) / (n0 + 2))
                cnt += 1
    print("t2: %d triples (n0, t, eps): ceil((1-eps) n) = m+t+1 always; max m eps / n0 = %s, max z (1-eps)/(n0+2) = %s"
          % (cnt, float(worst_m), float(worst_z)))

# ---------- t3 ----------
def graph_tensor(V1, V2, V3, E):
    """cells of T_G; returns (xvars, yvars, eqs) with eqs = list of lists of (xindex, yindex) monomials"""
    xs = {('v', u): i for i, u in enumerate(V1)}; ys = {('v', v): i for i, v in enumerate(V2)}
    eq12 = []; eqw = {w: [] for w in V3}
    for (a, b) in E:
        if a in V1 and b in V2: eq12.append([(xs[('v', a)], ys[('v', b)])])
        elif a in V1 and b in V3:
            ys[('p', a, b)] = len(ys); eqw[b].append((xs[('v', a)], ys[('p', a, b)]))
        elif a in V2 and b in V3:
            xs[('p', a, b)] = len(xs); eqw[b].append((xs[('p', a, b)], ys[('v', a)]))
        else: raise ValueError
    return len(xs), len(ys), eq12 + [e for e in eqw.values() if e]

def brute_count(nx, ny, eqs, q):
    c = 0
    for x in itertools.product(range(q), repeat=nx):
        for y in itertools.product(range(q), repeat=ny):
            if all(sum(x[i] * y[j] for i, j in e) % q == 0 for e in eqs): c += 1
    return c

def stratum_count(V1, V2, V3, E, q):
    """sum over supports A in V1, B in V2 (nonzero coordinates), A u B independent"""
    E12 = [(a, b) for a, b in E if a in V1 and b in V2]
    nb = {w: [a for a, b in E if b == w] for w in V3}
    tot = 0
    for ra in range(len(V1) + 1):
        for A in itertools.combinations(V1, ra):
            for rb in range(len(V2) + 1):
                for B in itertools.combinations(V2, rb):
                    if any(a in A and b in B for a, b in E12): continue
                    S = set(A) | set(B); e = 0
                    for w in V3:
                        d = len(nb[w])
                        e += d - (1 if any(u in S for u in nb[w]) else 0)
                    tot += (q - 1) ** (ra + rb) * q ** e
    return tot

def vc(V, E):
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            if all(a in C or b in C for a, b in E): return k

def rand_graph(rng, s1, s2, s3, p):
    V1 = ['a%d' % i for i in range(s1)]; V2 = ['b%d' % i for i in range(s2)]; V3 = ['c%d' % i for i in range(s3)]
    E = [(a, b) for (X, Y) in ((V1, V2), (V1, V3), (V2, V3)) for a in X for b in Y if rng.random() < p]
    return V1, V2, V3, E

def t3():
    rng = random.Random(633)
    nb = 0
    for trial in range(12):
        V1, V2, V3, E = rand_graph(rng, 2, 2, 2, 0.5)
        nx, ny, eqs = graph_tensor(V1, V2, V3, E)
        for q in (2, 3, 5):
            if q ** (nx + ny) > 400000: continue
            assert brute_count(nx, ny, eqs, q) == stratum_count(V1, V2, V3, E, q); nb += 1
    print("t3: stratum formula = brute force count of Z(F_q) on %d (graph, q) pairs" % nb)
    nd = 0; nyes = 0
    for trial in range(40):
        V1, V2, V3, E = rand_graph(rng, rng.randint(2, 4), rng.randint(2, 4), rng.randint(2, 4), 0.45)
        if not E: continue
        nx, ny, eqs = graph_tensor(V1, V2, V3, E); N = nx + ny
        VC = vc(V1 + V2 + V3, E); n12 = len(V1) + len(V2)
        for q in (2, 3, 4, 7, 16, 2 ** 20):
            Zc = stratum_count(V1, V2, V3, E, q)
            # R104: q^(N-VC) (1-1/q)^n12 <= |Z| <= 2^n12 q^(N-VC)
            assert (q - 1) ** n12 * q ** (N - VC) <= Zc * q ** n12 and Zc <= 2 ** n12 * q ** (N - VC)
        for m in (0, 1, 3):
            for t in (VC - 1, VC):
                if t < 0: continue
                s = 4 * (n12 + m); q = 2 ** s
                Zc = stratum_count(V1, V2, V3, E, q)
                # bias(S) = Zc / q^N * ((2q-1)/q^2)^m ; AR(S) >= m+t+1/2 iff bias^2 <= q^-(2m+2t+1)
                num = Zc ** 2 * (2 * q - 1) ** (2 * m) * q ** (2 * m + 2 * t + 1)
                den = q ** (2 * N) * q ** (4 * m)
                ans = num <= den
                assert ans == (VC >= t + 1); nd += 1; nyes += ans
    print("t3: R104 bounds hold for q in {2,3,4,7,16,2^20}; R131 (b) decision correct on %d instances (%d yes) at q = 2^(4(n12+m)), exact arithmetic"
          % (nd, nyes))

# ---------- t4, t5 ----------
def gf_tables(j):
    poly = {1: 0b11, 2: 0b111, 3: 0b1011, 5: 0b100101}[j]
    Q = 1 << j
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a & Q: a ^= poly
        return r
    return [[mul(a, b) for b in range(Q)] for a in range(Q)]

def rank2(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def expected_bias(n, j):
    M = gf_tables(j); Q = 1 << j; tot = Fraction(0)
    cnt = {}
    for x in itertools.product(range(Q), repeat=n):
        for y in itertools.product(range(Q), repeat=n):
            t = rank2([M[a][b] for a in x for b in y]); cnt[t] = cnt.get(t, 0) + 1
    for t, c in cnt.items(): tot += Fraction(c, 2 ** (n * t))
    return tot / Q ** (2 * n)

def brute_bias_22():
    M = gf_tables(2); Q = 4; n = 2; tot = 0
    pairs = [(x, y) for x in itertools.product(range(Q), repeat=n) for y in itertools.product(range(Q), repeat=n)]
    for T in range(256):
        Tb = [[[(T >> (4 * c + 2 * a + b)) & 1 for b in range(2)] for a in range(2)] for c in range(2)]
        for x, y in pairs:
            ok = True
            for c in range(2):
                v = 0
                for a in range(2):
                    for b in range(2):
                        if Tb[c][a][b]: v ^= M[x[a]][y[b]]
                if v: ok = False; break
            tot += ok
    return Fraction(tot, 256 * Q ** (2 * n))

def t4():
    tot = 0; n = 2
    for T in range(256):
        for x in itertools.product(range(2), repeat=2):
            for y in itertools.product(range(2), repeat=2):
                if all(sum(((T >> (4 * c + 2 * a + b)) & 1) * x[a] * y[b] for a in range(2) for b in range(2)) % 2 == 0
                       for c in range(2)): tot += 1
    e = Fraction(tot, 256 * 16); q = 2
    f = Fraction((2 * q ** n - 1) * q ** n + (q ** n - 1) ** 2, q ** (3 * n))
    assert e == f and f <= Fraction(3, q ** n)
    print("t4: E[bias] over all 256 tensors (n = 2, q = 2) = %s = closed form, <= 3 q^-n = %s" % (e, Fraction(3, 4)))

def subspaces(j):
    """all F_2-subspaces of F_2^j as sorted tuples of elements"""
    Q = 1 << j; seen = set()
    def span(gens):
        S = {0}
        for g in gens: S |= {s ^ g for s in S}
        return frozenset(S)
    frontier = {frozenset([0])}; seen |= frontier
    while frontier:
        new = set()
        for S in frontier:
            for v in range(1, Q):
                if v not in S:
                    U = frozenset(S | {s ^ v for s in S})
                    if U not in seen: seen.add(U); new.add(U)
        frontier = new
    return seen

def t5():
    a = expected_bias(2, 2); b = brute_bias_22()
    assert a == b
    print("t5: n = 2, j = 2, q = 2: formula %s = brute force over 256 tensors = %.6f" % (a, float(a)))
    for n, j in ((3, 2), (3, 3), (4, 2), (2, 3)):
        e = expected_bias(n, j); Q = 2 ** j; r = e * Q ** n
        assert r <= 2 + 16 * j * j
        print("t5: n = %d, j = %d: E[bias] Q^n = %.3f (bound %d)%s" % (n, j, float(r), 2 + 16 * j * j,
              "" if j <= n else "  [j > n: outside the theorem]"))
    for j in (2, 3, 5):
        M = gf_tables(j); subs = [S for S in subspaces(j) if len(S) > 1]; bad = 0; np_ = 0
        dim = lambda S: len(S).bit_length() - 1
        for X in subs:
            for Y in subs:
                t = rank2([M[x][y] for x in X if x for y in Y if y]); np_ += 1
                if t < min(j, dim(X) + dim(Y) - 1): bad += 1
        print("t5: linear Cauchy-Davenport in F_%d over F_2: %d pairs of nonzero subspaces, violations %d" % (2 ** j, np_, bad))
        assert bad == 0
    # Gaussian binomial bound used in the proof
    for q in (2, 3, 4, 5):
        for j in range(1, 12):
            for a_ in range(0, j + 1):
                g = Fraction(1)
                for i in range(a_): g *= Fraction(q ** (j - i) - 1, q ** (i + 1) - 1)
                assert g <= 4 * q ** (a_ * (j - a_))
    print("t5: Gaussian binomial [j, a]_q <= 4 q^(a(j-a)) for q <= 5, j <= 11")
    # exponent inequality e <= -jn
    for n in range(1, 30):
        for j in range(1, n + 1):
            for a_ in range(1, j + 1):
                for b_ in range(1, j + 1):
                    e = a_ * (j - a_) + b_ * (j - b_) + (a_ + b_) * n - 2 * j * n - n * min(j, a_ + b_ - 1)
                    assert e <= -j * n, (n, j, a_, b_)
    print("t5: exponent e(a, b) <= -jn for all 1 <= a, b <= j <= n <= 29")

def t6():
    for num, den in ((1, 2), (1, 3), (1, 10), (9, 10), (2, 7)):
        eps = Fraction(num, den)
        for n in range(1, 200):
            r0 = math.floor((1 - eps) * n); l = n - math.floor(eps * n); s = n - l
            assert s <= eps * n and 2 * n - (r0 + 1) <= n + eps * n and (n - r0) ** 2 >= (eps * n) ** 2
            # GR >= 2n - max(s + n, 2n - r0 - 1) >= (1 - eps) n
            assert 2 * n - max(s + n, 2 * n - r0 - 1) >= (1 - eps) * n
    print("t6: arithmetic of the reduction lemma: under (*), GR >= (1 - eps) n (the '- 1' of the text is slack)")

if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5(); t6()
