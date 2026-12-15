#!/usr/bin/env python3
"""Audit run 239, pass 1: proofs/MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md (ChatGPT round 20).

Standard library only. Exact arithmetic (Fractions) wherever an identity is claimed.
H1 Section 1: matrix over F_Q, independence of <= t columns, bias bound for every nonzero u, joint patterns.
H2 Section 2/3: (t-1)-wise independence of the mask given e; failure <=> second annihilator; union bound.
H3 Section 3: the smoothing identity E[g(Y)-g(X)] = (8/r)(G(1/4)-G(1/8)) with an ideal mask (random monotone g)
   and with the real matrix for tests depending on <= t-1 coordinates (there the fooling error is 0).
H4 Section 4: pmf ratio, tail, A <= 4B' + exp(-h/8) in the worst case, Russo by groups, hypergeometric step,
   exact one-group threshold increments on a real matrix.
H5 Section 5: the 2^(T+1)-1 cover for circuits with T NOT gates.
H6 Section 6: strips.
"""
import itertools, math, random
from fractions import Fraction as Fr

random.seed(239)
IRR = {4: 0x13, 5: 0x25, 6: 0x43}


def gf_mul(a, b, ell):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> ell & 1:
            a ^= IRR[ell]
    return r


def build(ell, t):
    """columns of M as k-bit integers (index 0..r-1 <-> alpha = 1..Q-1); also the k row masks."""
    Q = 1 << ell
    r = Q - 1
    rows = []
    for m in range(1, t + 1):
        pw = []
        for a in range(1, Q):
            x = 1
            for _ in range(m):
                x = gf_mul(x, a, ell)
            pw.append(x)
        for b in range(ell):
            rows.append(sum(((pw[i] >> b) & 1) << i for i in range(r)))
    basis, chosen = [], []          # row basis by elimination
    for row in rows:
        x = row
        for bvec in basis:
            x = min(x, x ^ bvec)
        if x:
            basis.append(x)
            chosen.append(row)
    k = len(chosen)
    cols = [sum(((chosen[j] >> i) & 1) << j for j in range(k)) for i in range(r)]
    return r, k, cols, chosen


def par(x):
    return bin(x).count("1") & 1


# ---------------------------------------------------------------- H1
def H1():
    out = []
    for ell, t, maxsub in ((4, 3, 6), (5, 3, 6), (5, 5, 6), (6, 4, 4), (6, 5, 4)):
        r, k, cols, rows = build(ell, t)
        Q = r + 1
        assert t <= k <= t * ell and all(cols)
        # independence: no nonempty subset of size <= min(t, maxsub) sums to zero (over F2 this is dependence)
        lim = min(t, maxsub)
        for j in range(1, lim + 1):
            for S in itertools.combinations(range(r), j):
                x = 0
                for i in S:
                    x ^= cols[i]
                assert x, (ell, t, S)
        # bias of every nonzero u: Gray code over row combinations
        bound = Fr((t - 1)) * math.isqrt(Q) if math.isqrt(Q) ** 2 == Q else None
        worst = 0
        cur = 0
        for g in range(1, 1 << k):
            cur ^= rows[(g & -g).bit_length() - 1]
            ones = bin(cur).count("1")
            assert cur != 0
            worst = max(worst, abs(r - 2 * ones))
        lhs = worst
        rhs = (t - 1) * math.sqrt(Q) + 1
        assert lhs <= rhs + 1e-9, (ell, t, lhs, rhs)
        out.append("(ell=%d,t=%d): r=%d k=%d max|sum|=%d <= %.2f" % (ell, t, r, k, lhs, rhs))
    # joint patterns for distinct nonzero u, v (ell=5, t=3)
    r, k, cols, rows = build(5, 3)
    beta = ((3 - 1) * math.sqrt(32) + 1) / r
    comb = [0] * (1 << k)
    for u in range(1, 1 << k):
        low = (u & -u).bit_length() - 1
        comb[u] = comb[u & (u - 1)] ^ rows[low]
    full = (1 << r) - 1
    mn, mx, cnt = r, 0, 0
    for u in range(1, 1 << k):
        cu = comb[u]
        for v in range(u + 1, 1 << k):
            cv = comb[v]
            c11 = bin(cu & cv).count("1")
            c10 = bin(cu & ~cv & full).count("1")
            c01 = bin(~cu & cv & full).count("1")
            c00 = r - c11 - c10 - c01
            lo, hi = min(c11, c10, c01, c00), max(c11, c10, c01, c00)
            mn, mx = min(mn, lo), max(mx, hi)
            cnt += 1
    assert mn >= r * (0.25 - 0.75 * beta) - 1e-9 and mx <= r * (0.25 + 0.75 * beta) + 1e-9
    print("H1 Section 1:", "; ".join(out))
    print("H1 joint patterns (ell=5,t=3): %d pairs u<v, counts in [%d,%d] within r(1/4 -+ 3beta/4) = [%.2f,%.2f]"
          % (cnt, mn, mx, r * (0.25 - 0.75 * beta), r * (0.25 + 0.75 * beta)))


# ---------------------------------------------------------------- H2
def span_dim(vecs):
    basis = []
    for x in vecs:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis)


def H2():
    r, k, cols, rows = build(4, 3)
    t = 3
    # mask bits given e: (t-1)-wise independent uniform
    n_checked = 0
    for e in range(r):
        us = [u for u in range(1 << k) if par(u & cols[e])]
        assert len(us) == 1 << (k - 1)
        others = [i for i in range(r) if i != e]
        for S in itertools.combinations(others, t - 1):
            cnt = {}
            for u in us:
                key = tuple(par(u & cols[i]) for i in S)
                cnt[key] = cnt.get(key, 0) + 1
            assert len(cnt) == 1 << (t - 1) and len(set(cnt.values())) == 1
            n_checked += 1
    # positive control: t-wise fails given e for some set (a dependent set of t+1 columns must exist? not
    # necessarily at size t+1; report the smallest dependent set size instead)
    dmin = None
    for j in range(1, 9):
        for S in itertools.combinations(range(r), j):
            x = 0
            for i in S:
                x ^= cols[i]
            if x == 0:
                dmin = j
                break
        if dmin:
            break
    # failure <=> some v outside {0,u} annihilates X; exact failure probability against the union bound
    worst_ratio = Fr(0)
    n_x = 0
    for u in range(1, 1 << k):
        H = [i for i in range(r) if not par(u & cols[i])]
        outside = [i for i in range(r) if par(u & cols[i])]
        vs = [v for v in range(1, 1 << k) if v != u]
        for p in (Fr(1, 4), Fr(1, 2)):
            fail = Fr(0)
            if u % 37 == 1:      # exact enumeration on a sample of u (cost)
                for bits in range(1 << len(H)):
                    X = [cols[H[i]] for i in range(len(H)) if bits >> i & 1]
                    d = span_dim(X)
                    spans = d == k - 1
                    ann = any(all(not par(v & c) for c in X) for v in vs)
                    assert spans != ann
                    if spans:
                        e = outside[bits % len(outside)]
                        assert span_dim(X + [cols[e]]) == k
                    else:
                        w = bin(bits).count("1")
                        fail += p ** w * (1 - p) ** (len(H) - w)
                    n_x += 1
                ub = sum((1 - p) ** sum(1 for i in H if par(v & cols[i])) for v in vs)
                assert fail <= ub
                worst_ratio = max(worst_ratio, fail / ub)
    print("H2 Sections 2-3 (ell=4,t=3,r=15,k=%d): mask given e uniform on all %d (e, 2-subsets); smallest "
          "dependent column set has size %d (> t); %d (u, X): fails to span <=> annihilated by a v outside "
          "{0,u}; spanning X plus any outside column spans; exact failure <= union bound (max ratio %.3f)"
          % (k, n_checked, dmin, n_x, float(worst_ratio)))


# ---------------------------------------------------------------- polynomials in p
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    c = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def pint(a, lo, hi):
    return sum(c * (hi ** (i + 1) - lo ** (i + 1)) / (i + 1) for i, c in enumerate(a))


def peval(a, x):
    return sum(c * x ** i for i, c in enumerate(a))


P = [Fr(0), Fr(1)]
Q1 = [Fr(1), Fr(-1)]


def ppow(a, n):
    r = [Fr(1)]
    for _ in range(n):
        r = pmul(r, a)
    return r


def rand_monotone(r, gens=4):
    G = [random.randrange(1, 1 << r) for _ in range(random.randint(1, gens))]
    return [1 if any(x & g == g for g in G) else 0 for x in range(1 << r)]


def Gpoly(g, r):
    out = [Fr(0)]
    for x in range(1 << r):
        if g[x]:
            w = bin(x).count("1")
            out = padd(out, pmul(ppow(P, w), ppow(Q1, r - w)))
    return out


def H3():
    # ideal mask (independent fair bits on the coordinates other than e)
    r = 5
    n_g = 0
    for _ in range(25):
        g = rand_monotone(r)
        tot = [Fr(0)]
        for e in range(r):
            oth = [i for i in range(r) if i != e]
            for mask in range(1 << (r - 1)):
                Hs = [oth[i] for i in range(r - 1) if mask >> i & 1]
                for sub in range(1 << len(Hs)):
                    X = sum(1 << Hs[i] for i in range(len(Hs)) if sub >> i & 1)
                    inc = g[X | 1 << e] - g[X]
                    if inc:
                        w = bin(sub).count("1")
                        tot = padd(tot, [c * Fr(inc, r * (1 << (r - 1)))
                                         for c in pmul(ppow(P, w), ppow(Q1, len(Hs) - w))])
        lhs = 4 * pint(tot, Fr(1, 4), Fr(1, 2))
        G = Gpoly(g, r)
        rhs = Fr(8, r) * (peval(G, Fr(1, 4)) - peval(G, Fr(1, 8)))
        assert lhs == rhs, (lhs, rhs)
        n_g += 1
    # real matrix, tests depending on <= t-1 = 2 coordinates: exact equality (fooling error 0);
    # tests on 3 coordinates: report the deviation
    rr, k, cols, rows = build(4, 3)

    def increment(J, gj):        # gj: monotone truth table on |J| bits
        tot = [Fr(0)]
        wgt = Fr(1, rr * (1 << (k - 1)))
        for e in range(rr):
            for u in range(1 << k):
                if not par(u & cols[e]):
                    continue
                Hs = [idx for idx, i in enumerate(J) if i != e and not par(u & cols[i])]
                ebit = sum(1 << idx for idx, i in enumerate(J) if i == e)
                for sub in range(1 << len(Hs)):
                    X = sum(1 << Hs[i] for i in range(len(Hs)) if sub >> i & 1)
                    inc = gj[X | ebit] - gj[X]
                    if inc:
                        w = bin(sub).count("1")
                        tot = padd(tot, [c * wgt * inc for c in pmul(ppow(P, w), ppow(Q1, len(Hs) - w))])
        return 4 * pint(tot, Fr(1, 4), Fr(1, 2))

    def ideal(J, gj):
        m = len(J)
        G = Gpoly(gj, m)             # other coordinates are irrelevant
        return Fr(8, rr) * (peval(G, Fr(1, 4)) - peval(G, Fr(1, 8)))

    n2 = 0
    for J in itertools.combinations(range(rr), 2):
        for gj in ([0, 0, 0, 1], [0, 1, 1, 1], [0, 1, 0, 1]):
            assert increment(J, gj) == ideal(J, gj)
            n2 += 1
    dev = Fr(0)
    n3 = 0
    and3 = [0] * 7 + [1]
    or3 = [0] + [1] * 7
    for J in itertools.combinations(range(rr), 3):
        for gj in (and3, or3):
            dev = max(dev, abs(increment(J, gj) - ideal(J, gj)))
            n3 += 1
    print("H3 Section 3: ideal mask, r=5, %d random monotone g: E[g(Y)-g(X)] = (8/r)(G(1/4)-G(1/8)) exactly; "
          "real matrix (r=15, t=3): exact equality for all %d tests on 2 coordinates; on 3 coordinates (%d tests) "
          "max deviation %.5f (= %s; 8/r = %.4f)" % (n_g, n2, n3, float(dev), dev, 8 / rr))


# ---------------------------------------------------------------- H4
def binpmf(h, p):
    return [math.comb(h, m) * p ** m * (1 - p) ** (h - m) for m in range(h + 1)]


def H4():
    worst_ratio, worst_slack = 0.0, -1.0
    for h in range(1, 301):
        for p in (0.25, 0.3, 0.375, 0.45, 0.5):
            a = binpmf(h, p)
            b = binpmf(h - 1, p) + [0.0]
            for m in range(h + 1):
                if 4 * m <= 3 * h and m < h:
                    ratio = a[m] / b[m]
                    assert abs(ratio - h * (1 - p) / (h - m)) < 1e-9 * max(1, ratio) and ratio <= 4 + 1e-12
                    worst_ratio = max(worst_ratio, ratio)
            tail = sum(a[m] for m in range(h + 1) if 4 * m > 3 * h)
            assert tail <= math.exp(-h / 8) + 1e-15
            # worst case of A - 4B' over all first differences D with values in [0,1]
            wc = sum(max(0.0, a[m] - 4 * b[m]) for m in range(h + 1))
            assert wc <= math.exp(-h / 8) + 1e-15
            worst_slack = max(worst_slack, wc / math.exp(-h / 8))
    # Russo by groups: d/dp E g(X) = sum_j h_j B_j'(p), exact, two groups
    n_r = 0
    for _ in range(40):
        hs = (random.randint(1, 4), random.randint(1, 3))
        os_ = (random.randint(0, 2), random.randint(0, 2))
        # monotone g of the two counts (counts up to h_j + o_j)
        tab = {}
        for c0 in range(hs[0] + os_[0] + 2):
            for c1 in range(hs[1] + os_[1] + 2):
                lo = max([tab.get((c0 - 1, c1), 0), tab.get((c0, c1 - 1), 0)])
                tab[(c0, c1)] = max(lo, 1 if random.random() < 0.2 else 0)
        E = [Fr(0)]
        for c0 in range(hs[0] + 1):
            for c1 in range(hs[1] + 1):
                if tab[(c0, c1)]:
                    E = padd(E, [math.comb(hs[0], c0) * math.comb(hs[1], c1) * c for c in
                                 pmul(pmul(ppow(P, c0 + c1), ppow(Q1, hs[0] - c0)), ppow(Q1, hs[1] - c1))])
        dE = [E[i] * i for i in range(1, len(E))] or [Fr(0)]
        S = [Fr(0)]
        for j in (0, 1):
            hj = list(hs)
            hj[j] -= 1
            for c0 in range(hj[0] + 1):
                for c1 in range(hj[1] + 1):
                    up = (c0 + 1, c1) if j == 0 else (c0, c1 + 1)
                    d = tab[up] - tab[(c0, c1)]
                    if d:
                        S = padd(S, [hs[j] * d * math.comb(hj[0], c0) * math.comb(hj[1], c1) * c for c in
                                     pmul(pmul(ppow(P, c0 + c1), ppow(Q1, hj[0] - c0)), ppow(Q1, hj[1] - c1))])
        for x in (Fr(1, 4), Fr(1, 3), Fr(1, 2), Fr(2, 7)):
            assert peval(dE, x) == peval(S, x)
        n_r += 1
    # hypergeometric step: group density outside [1/4,3/4] => sample of size m0 has density outside [1/3,2/3]
    # with probability >= 1/2 (note: Chebyshev needs m0 >= 72; exact values below)
    hyp = []
    for N, m0 in ((72, 72), (100, 72), (400, 72), (400, 30), (400, 12), (60, 6)):
        worst = 0.0
        for K in range(0, N + 1):
            if 4 * K >= N and 4 * K <= 3 * N:
                continue
            inside = 0.0
            for s in range(max(0, m0 - (N - K)), min(K, m0) + 1):
                if 3 * s >= m0 and 3 * s <= 2 * m0:
                    inside += math.comb(K, s) * math.comb(N - K, m0 - s) / math.comb(N, m0)
            worst = max(worst, inside)
        hyp.append("N=%d,m0=%d: %.3f" % (N, m0, worst))
        if m0 >= 72:
            assert worst <= 0.5
    # exact one-group thresholds on a real matrix (ell=5, t=3): r * E[g(Y)-g(X)], unconditioned
    r, k, cols, rows = build(5, 3)
    comb = [0] * (1 << k)
    hist = {}
    for u in range(1, 1 << k):
        comb[u] = comb[u & (u - 1)] ^ rows[(u & -u).bit_length() - 1]
        o = bin(comb[u]).count("1")
        hist[o] = hist.get(o, 0) + 1
    best = Fr(0)
    for a in range(1, r + 1):
        tot = Fr(0)
        for o, mult in hist.items():
            h = r - o
            if a - 1 > h:
                continue
            poly = [math.comb(h, a - 1) * c for c in pmul(ppow(P, a - 1), ppow(Q1, h - a + 1))]
            tot += Fr(o * mult, r * (1 << (k - 1))) * 4 * pint(poly, Fr(1, 4), Fr(1, 2))
        best = max(best, tot)
    assert best * r <= 144
    print("H4 Section 4: h <= 300, five p: pmf ratio = h(1-p)/(h-m) <= %.3f on m <= 3h/4; tail and the worst "
          "case of A - 4B' are <= exp(-h/8) (max quotient %.3f); Russo by groups exact on %d random "
          "(h, o, g); hypergeometric step, max Pr[sample density in [1/3,2/3] | group density outside "
          "[1/4,3/4]]: %s; one-group thresholds on the real matrix (r=31, k=%d): max_a r*E[g(Y)-g(X)] = %.3f "
          "(<= 144; weights of H_u: %s)" % (worst_ratio, worst_slack, n_r, "; ".join(hyp), k, float(best * r),
                                           sorted(r - o for o in hist)))


# ---------------------------------------------------------------- H5
def H5():
    n = 5
    N = 1 << n
    n_circ = n_edges = 0
    maxtests = 0
    for _ in range(400):
        T = random.randint(1, 3)
        size = random.randint(6, 14)
        gates = []                       # ('in', i) implicit; gates refer to indices < n + position
        notpos = sorted(random.sample(range(size - 1), T))
        for gi in range(size):
            if gi in notpos:
                gates.append(("not", random.randrange(n + gi)))
            else:
                gates.append((random.choice(("and", "or")), random.randrange(n + gi), random.randrange(n + gi)))

        def run(x, hard=None, stop=None):
            """evaluate; hard = dict NOT-ordinal -> forced output; returns (values, list of NOT inputs)"""
            val = [(x >> i) & 1 for i in range(n)]
            nin = []
            ordn = 0
            for g in gates:
                if g[0] == "not":
                    nin.append(val[g[1]])
                    if hard is not None and ordn in hard:
                        val.append(hard[ordn])
                    else:
                        val.append(1 - val[g[1]])
                    ordn += 1
                elif g[0] == "and":
                    val.append(val[g[1]] & val[g[2]])
                else:
                    val.append(val[g[1]] | val[g[2]])
            return val, nin

        f = [run(x)[0][-1] for x in range(N)]
        tests = {}
        for i in range(T):
            for a in itertools.product((0, 1), repeat=i):
                hard = dict(enumerate(a))
                tests[("not", i, a)] = [run(x, hard)[1][i] for x in range(N)]
        for a in itertools.product((0, 1), repeat=T):
            tests[("out", a)] = [run(x, dict(enumerate(a)))[0][-1] for x in range(N)]
        assert len(tests) == 2 ** (T + 1) - 1
        maxtests = max(maxtests, len(tests))
        for tt in tests.values():       # monotone
            for x in range(N):
                for i in range(n):
                    if not x >> i & 1:
                        assert tt[x] <= tt[x | 1 << i]
        for x in range(N):
            for y in range(N):
                if x & y == x and f[x] == 0 and f[y] == 1:      # every comparable 0 -> 1 pair, not only edges
                    assert any(tt[x] == 0 and tt[y] == 1 for tt in tests.values())
                    n_edges += 1
        n_circ += 1
    print("H5 Section 5: %d random circuits on 5 inputs with T = 1..3 NOT gates: the 2^(T+1)-1 hardwired tests "
          "are monotone and every comparable pair with f(x)=0, f(y)=1 (%d pairs) has a test going 0 -> 1"
          % (n_circ, n_edges))


# ---------------------------------------------------------------- H6
def H6():
    r = 6
    N = 1 << r
    n_e = 0
    for _ in range(60):
        f = rand_monotone(r, gens=6)
        if sum(f) in (0, N):
            continue
        for w in (1, 2, 3):
            strips = []
            for a in range(-w, r + 1):
                F = []
                for x in range(N):
                    wt = bin(x).count("1")
                    F.append(0 if wt < a else (1 if wt > a + w else f[x]))
                for x in range(N):
                    for i in range(r):
                        if not x >> i & 1:
                            assert F[x] <= F[x | 1 << i]
                strips.append(F)
            assert len(strips) == r + w + 1
            for x in range(N):
                for i in range(r):
                    y = x | 1 << i
                    if y != x and f[x] == 0 and f[y] == 1:
                        c = sum(1 for F in strips if F[x] == 0 and F[y] == 1)
                        # the note counts the w strips containing both endpoints (lower bound w);
                        # the two strips containing exactly one endpoint are raised as well
                        both = sum(1 for a in range(-w, r + 1)
                                   if a <= bin(x).count("1") and bin(y).count("1") <= a + w)
                        assert both == w and c == w + 2, (c, w)
                        n_e += 1
    print("H6 Section 6: random monotone f on 6 bits, w = 1, 2, 3: the r+w+1 strips are monotone and every "
          "critical edge has both endpoints in exactly w intervals and is raised by exactly w + 2 strips "
          "(%d (edge, w) pairs)" % n_e)


H1()
H2()
H3()
H4()
H5()
H6()
print("ALL TESTS PASSED")
