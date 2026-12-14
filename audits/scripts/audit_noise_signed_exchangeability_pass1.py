#!/usr/bin/env python3
"""Second AI audit, run 225: proofs/CLIQUE_NOISE_SIGNED_EXCHANGEABILITY_CHATGPT.md
Exact (Fraction) tests of Sections 1, 2, 3, 5 on small cubes, and the tail
estimate of Section 4 on one moderate instance.  Standard library only.
Usage: python3 audits/scripts/audit_noise_signed_exchangeability_pass1.py
"""
import itertools, random, math
from fractions import Fraction as Fr
from math import comb

rnd = random.Random(20261214)
pc = lambda x: bin(x).count("1")


def monotone_functions(b):
    """all monotone Boolean functions on b bits, as truth tables (tuples)."""
    pts = range(1 << b)
    out = []
    for tt in itertools.product((0, 1), repeat=1 << b):
        if all(tt[x] <= tt[x | (1 << i)] for x in pts for i in range(b)):
            out.append(tt)
    return out


def rand_dist(support, rnd):
    w = [rnd.randint(0, 5) for _ in support]
    if sum(w) == 0:
        w[0] = 1
    s = sum(w)
    return {x: Fr(wi, s) for x, wi in zip(support, w) if wi}


def rand_upset(r, rnd, density=0.25):
    gens = [x for x in range(1 << r) if rnd.random() < density / 2 and x]
    if not gens:
        gens = [rnd.randrange(1, 1 << r)]
    return [int(any(x & g == g for g in gens)) for x in range(1 << r)]


# ---------------------------------------------------------------- Section 1
def section1(trials=300):
    r, n = 4, 4
    mon = {b: monotone_functions(b) for b in (1, 2, 3)}
    Fs = monotone_functions(n)
    checked = 0
    for _ in range(trials):
        # N dominates P coordinatewise through an OR coupling, so marginal gaps are >= 0
        P = rand_dist(list(range(1 << r)), rnd)
        N = {}
        noise = rand_dist(list(range(1 << r)), rnd)
        for x, px in P.items():
            for m, pm in noise.items():
                N[x | m] = N.get(x | m, 0) + px * pm
        gaps = [sum(q for x, q in N.items() if x >> j & 1) - sum(q for x, q in P.items() if x >> j & 1)
                for j in range(r)]
        a = min(gaps)
        if a <= 0:
            continue
        # random maps: each output is ('c',0/1) or ('v',j); arbitrary joint law (3 maps)
        maps = []
        for _m in range(3):
            maps.append([('c', rnd.randint(0, 1)) if rnd.random() < 0.4 else ('v', rnd.randrange(r))
                         for _ in range(n)])
        wts = rand_dist([0, 1, 2], rnd)

        def app(phi, x):
            y = 0
            for i, (kind, v) in enumerate(phi):
                bit = v if kind == 'c' else (x >> v & 1)
                y |= bit << i
            return y
        F = rnd.choice(Fs)
        for b in (1, 2, 3):
            # eps_b: exact maximum of E_P g - E_N g over monotone g depending on <= b of the r inputs
            eps = Fr(0)
            for S in itertools.combinations(range(r), b):
                for tt in mon[b]:
                    def g(x):
                        idx = sum(((x >> j) & 1) << i for i, j in enumerate(S))
                        return tt[idx]
                    val = sum(q * g(x) for x, q in P.items()) - sum(q * g(x) for x, q in N.items())
                    eps = max(eps, val)
            if eps >= 1:
                continue
            Delta = D = EV = PrU = Fr(0)
            for mi, q in wts.items():
                phi = maps[mi]
                U = len({v for kind, v in phi if kind == 'v'})
                V = sum(1 for kind, v in phi if kind == 'v')
                dl = sum(px * F[app(phi, x)] for x, px in P.items()) - sum(px * F[app(phi, x)] for x, px in N.items())
                if U <= b:
                    assert dl <= eps, "conditional bound fails"
                Delta += q * dl
                D += q * (sum(px * pc(app(phi, x)) for x, px in N.items()) - sum(px * pc(app(phi, x)) for x, px in P.items()))
                EV += q * V
                PrU += q * (U > b)
            assert Delta <= eps + (1 - eps) * PrU
            assert D >= a * EV >= a * (b + 1) * PrU
            assert D >= a * (b + 1) * max(Fr(0), (Delta - eps) / (1 - eps))
            checked += 1
    # size bound: minterm DNF of a monotone function of b variables has < b 2^b gates
    for b in (1, 2, 3, 4):
        worst = 0
        for tt in monotone_functions(b):
            mins = [x for x in range(1 << b) if tt[x] and not any(tt[x & ~(1 << i)] for i in range(b) if x >> i & 1)]
            if tt[0]:
                gates = 0
            else:
                gates = sum(pc(x) - 1 for x in mins) + max(0, len(mins) - 1)
            worst = max(worst, gates)
        assert worst <= b * 2 ** b
        print(f"S1 size: b={b}: largest minterm DNF has {worst} gates <= b 2^b = {b * 2 ** b}")
    for s in (2 ** 10, 2 ** 20, 2 ** 40, 10 ** 30):
        b = math.floor(math.log2(s) - 2 * math.log2(math.log2(s)))
        assert b >= 1 and b * 2 ** b <= s
    print(f"S1: Delta <= eps + (1-eps) Pr[U>b], D >= a E[V] >= a(b+1) Pr[U>b] and the consequence: OK on {checked} exact cases (r = n = 4, b = 1, 2, 3, dependent maps)")


# ---------------------------------------------------------------- Section 2
def turan(R, k):
    """edges of the Turan graph T(R, k-1)."""
    parts = k - 1
    sizes = [R // parts + (1 if i < R % parts else 0) for i in range(parts)]
    return (R * R - sum(z * z for z in sizes)) // 2


def section2(trials=40):
    for R in range(2, 60):
        for k in range(2, R + 1):
            r = comb(R, 2)
            assert Fr(r - turan(R, k)) >= Fr(R * R, 2 * (k - 1)) - Fr(R, 2)
    print("S2: r - ex(R,K_k) >= R^2/(2(k-1)) - R/2 for all 2 <= k <= R < 60 (Turan numbers computed exactly)")
    R, k = 5, 3
    V = range(R)
    edges = list(itertools.combinations(V, 2))
    r = len(edges)
    eidx = {e: i for i, e in enumerate(edges)}
    cl = [sum(1 << eidx[e] for e in itertools.combinations(S, 2)) for S in itertools.combinations(V, k)]
    has = [int(any(x & c == c for c in cl)) for x in range(1 << r)]
    # brute-force Turan number
    ex = max(pc(x) for x in range(1 << r) if not has[x])
    assert ex == turan(R, k)
    ok = 0
    for _ in range(trials):
        p = Fr(rnd.randint(1, 9), 10)
        a = p - Fr(k * (k - 1), R * (R - 1))
        masks = [rnd.randrange(1 << r) for _ in range(3)]
        wts = rand_dist([0, 1, 2], rnd)
        z = sum(q * (r - pc(masks[i])) for i, q in wts.items())
        # exact laws
        Nlaw = [p ** pc(x) * (1 - p) ** (r - pc(x)) for x in range(1 << r)]
        D = Fr(0); miss = Fr(0); rej = Fr(0)
        for i, q in wts.items():
            M = masks[i]
            for x in range(1 << r):
                y = x | M
                D += q * Nlaw[x] * pc(y)
                miss += q * Nlaw[x] * (r - pc(y))
                rej += q * Nlaw[x] * (1 - has[y])
            for c in cl:
                D -= q * Fr(1, len(cl)) * pc(c | M)
        assert D == a * z and miss == (1 - p) * z
        assert miss >= rej * (r - ex)          # Turan step, with 1 - delta = rej
        if a > 0:
            assert D >= a * rej / (1 - p) * (Fr(R * R, 2 * (k - 1)) - Fr(R, 2))
        ok += 1
    print(f"S2: D = a z, E missing = (1-p) z, Turan step and final bound: OK on {ok} exact cases (R = 5, k = 3, correlated masks)")
    # asymptotic claim Omega(R^2 / log R) in the regime alpha = Theta(k), alpha >> log R, k = o(R)
    for L in (50.0, 200.0, 1000.0):
        eta = 0.05
        alpha = math.ceil(L ** (1 + eta)); k = 16 * alpha; R = math.ceil(L ** (2 + 3 * eta))
        p = R ** (-2 / (alpha - 1)); a = p - k * (k - 1) / (R * (R - 1))
        bound = a * 0.5 / (1 - p) * (R * R / (2 * (k - 1)) - R / 2)
        print(f"S2 regime L={L:g}: alpha={alpha} k={k} R={R} p={p:.4f} a={a:.4f} bound/(R^2/log R)={bound / (R * R / math.log(R)):.4f}")
    # small k: the Omega(R^2/log R) claim needs alpha = Omega(log R)
    R = 10 ** 6; alpha = 4; k = 4
    p = R ** (-2 / (alpha - 1)); a = p - k * (k - 1) / (R * (R - 1))
    bound = a * 0.5 / (1 - p) * (R * R / (2 * (k - 1)) - R / 2)
    print(f"S2 outside the regime (R=1e6, alpha=k=4): bound/(R^2/log R) = {bound / (R * R / math.log(R)):.2e} (small: alpha = Omega(log R) is needed)")


# ---------------------------------------------------------------- Sections 3 and 5
def group_weights(x, groups):
    return tuple(pc(x & g) for g in groups)


def sections35(groups, r, trials, label):
    """groups: list of bitmasks partitioning the r coordinates (one group = Section 3)."""
    d = len(groups)
    sizes = [pc(g) for g in groups]
    cells = list(itertools.product(*[range(z + 1) for z in sizes]))
    byW = {}
    for x in range(1 << r):
        byW.setdefault(group_weights(x, groups), []).append(x)
    Q = len(cells)
    le = lambda v, w: all(i <= j for i, j in zip(v, w))
    checked = viol = 0
    maxmin = 0
    for _ in range(trials):
        F = rand_upset(r, rnd)
        ones = [x for x in range(1 << r) if F[x]]
        u = {w: Fr(sum(F[x] for x in xs), len(xs)) for w, xs in byW.items()}
        # u nondecreasing in every group weight
        assert all(u[v] <= u[w] for v in cells for w in cells if le(v, w))
        # T: random monotone Boolean function of the weight vector
        gens = rnd.sample(cells, rnd.randint(1, 2))
        T = {w: int(any(le(g, w) for g in gens)) for w in cells}
        H = {w: T[w] * u[w] for w in cells}
        assert all(H[v] <= H[w] for v in cells for w in cells if le(v, w))
        levels = sorted({h for h in H.values() if h > 0})
        # level decomposition H = sum_l (t_l - t_{l-1}) [H >= t_l], mass = max H <= 1
        prev = Fr(0); dec = []
        for t in levels:
            dec.append((t - prev, {w: int(H[w] >= t) for w in cells})); prev = t
        assert all(sum(c * S[w] for c, S in dec) == H[w] for w in cells) and prev <= 1
        for c, S in dec:
            mins = [w for w in cells if S[w] and not any(S[v] for v in cells if v != w and le(v, w))]
            maxmin = max(maxmin, len(mins))
            assert len(mins) <= Q
            assert all(S[w] == int(any(le(m, w) for m in mins)) for w in cells)   # threshold DNF
        # pairs
        m = rnd.randint(1, 4)
        Ps = [rand_dist(rnd.sample(ones, min(len(ones), 4)), rnd) for _ in range(m)]
        Ns = []
        for _i in range(m):
            cw = rand_dist(rnd.sample(cells, min(len(cells), 3)), rnd)    # mixture of product slices
            Nd = {}
            for w, q in cw.items():
                for x in byW[w]:
                    Nd[x] = Nd.get(x, 0) + q / len(byW[w])
            Ns.append(Nd)
        for zero_sum in (False, True):
            c = [Fr(rnd.randint(-6, 6), 2) for _ in range(m)]
            if zero_sum:
                if m == 1:
                    continue
                c[-1] = -sum(c[:-1])
            mu = {}
            for ci, Pd, Nd in zip(c, Ps, Ns):
                for x, q in Pd.items():
                    mu[x] = mu.get(x, 0) + ci * q
                for x, q in Nd.items():
                    mu[x] = mu.get(x, 0) - ci * q
            integ = lambda fn: sum(q * fn(x) for x, q in mu.items())
            gw = lambda x: group_weights(x, groups)
            lam = integ(lambda x: F[x])
            l = [sum(q for x, q in Pd.items() if T[gw(x)]) + sum(q for x, q in Nd.items() if not T[gw(x)])
                 for Pd, Nd in zip(Ps, Ns)]
            E = sum(abs(ci) * li for ci, li in zip(c, l))
            mT = integ(lambda x: T[gw(x)])
            mH = integ(lambda x: H[gw(x)])
            assert abs(lam - (-mT + mH)) <= E                       # key inequality
            assert -mT == sum(ci * (1 - li) for ci, li in zip(c, l))
            tests = [integ(lambda x, S=S: S[gw(x)]) for _c, S in dec]
            assert mH == sum(cc * t for (cc, _S), t in zip(dec, tests))
            feasible_here = (-mT <= 1) and all(t <= 0 for t in tests)
            if feasible_here:
                assert lam <= 1 + E
            if sum(c) == 0:
                assert -mT <= E and lam <= 2 * E + mH
                if lam > 2 * E:
                    assert max(tests) >= lam - 2 * E > 0
                    viol += 1
                if all(t <= 0 for t in tests):
                    assert lam <= 2 * E
            checked += 1
        # corollary of Section 4: a measure invariant under the group permutations
        coef = {w: Fr(rnd.randint(-3, 3)) for w in cells}
        lamx = sum(coef[w] * u[w] for w in cells)          # <mu,F> for mu = sum_w coef_w * uniform(slice w)
        if d == 1:
            # u(W) = sum_j (u(j) - u(j-1)) T_j, T_0 the constant 1
            thr = [sum(coef[w] for w in cells if w[0] >= j) for j in range(r + 1)]
            us = [u[(j,)] for j in range(r + 1)]
            assert lamx == us[0] * thr[0] + sum((us[j] - us[j - 1]) * thr[j] for j in range(1, r + 1))
            if all(t <= 0 for t in thr):
                assert lamx <= 0
    print(f"{label}: key inequality |<mu,F> + <mu,T> - <mu,H>| <= E, -<mu,T> = sum c_i (1 - l_i), level decomposition "
          f"with threshold DNFs (largest antichain {maxmin} <= Q = {Q}), bounds 1 + E and 2E, violated test when "
          f"lambda > 2E ({viol} cases): OK on {checked} exact signed combinations")


def section3_separated(trials=600):
    """Section 3 with small or zero leakage, so that the case lambda > 2E occurs."""
    r = 6
    byW = {}
    for x in range(1 << r):
        byW.setdefault(pc(x), []).append(x)
    hit = exact0 = 0
    for _ in range(trials):
        F = rand_upset(r, rnd, 0.5)
        w = rnd.randint(2, r - 1)
        low = [x for x in range(1 << r) if F[x] and pc(x) < w]
        if not low:
            continue
        u = [Fr(sum(F[x] for x in byW[j]), len(byW[j])) for j in range(r + 1)]
        m = rnd.randint(2, 4)
        leak = rnd.random() < 0.3
        Ps = [rand_dist(rnd.sample(low, min(len(low), 3)), rnd) for _ in range(m)]
        Ns = []
        for _i in range(m):
            ws = [j for j in range(w, r + 1)] + ([w - 1] if leak else [])
            cw = rand_dist(ws, rnd)
            Ns.append({x: q / len(byW[j]) for j, q in cw.items() for x in byW[j]})
        c = [Fr(rnd.randint(-6, 6), 2) for _ in range(m)]
        c[-1] = -sum(c[:-1])
        mu = {}
        for ci, Pd, Nd in zip(c, Ps, Ns):
            for x, q in Pd.items():
                mu[x] = mu.get(x, 0) + ci * q
            for x, q in Nd.items():
                mu[x] = mu.get(x, 0) - ci * q
        lam = sum(q * F[x] for x, q in mu.items())
        E = sum(abs(ci) * (sum(q for x, q in Pd.items() if pc(x) >= w) + sum(q for x, q in Nd.items() if pc(x) < w))
                for ci, Pd, Nd in zip(c, Ps, Ns))
        thr = [sum(q for x, q in mu.items() if pc(x) >= j) for j in range(r + 1)]
        assert thr[0] == 0
        if lam > 2 * E:
            assert max(thr[1:]) >= lam - 2 * E
            hit += 1
        if E == 0:
            exact0 += 1
            # exact separation: lambda <= <mu,H> <= max(0, max_j <mu,T_j>)
            assert lam <= max(Fr(0), max(thr[1:]))
            # after the correction by gamma (delta_1 - delta_0), gamma = max(0, max_j <mu,T_j>): objective <= 0
            gamma = max(Fr(0), max(thr[1:]))
            assert lam - gamma <= 0
    print(f"S3 separated (r = 6, zero-sum coefficients): lambda > 2E in {hit} cases, each with a weight threshold of "
          f"integral >= lambda - 2E; {exact0} cases with E = 0, objective after the extremal correction <= 0")


# ---------------------------------------------------------------- Section 4
def section4():
    def binom_tail_ge(n, p, t):   # Pr[Bin(n,p) >= t]
        return sum(comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(max(t, 0), n + 1))
    R, k, p, thmax = 40, 6, 0.97, 0.5
    r = comb(R, 2); kk = comb(k, 2)
    w = math.ceil((1 + thmax) * r / 2)
    worst = 0.0
    for th in (0.0, 0.1, 0.25, 0.4, 0.5):
        lp = binom_tail_ge(r - kk, th, w - kk) if th > 0 else float(kk >= w)
        pn = p + (1 - p) * th
        ln = 1 - binom_tail_ge(r, pn, w)
        # Hoeffding: deviations t_P = w - kk - th (r - kk), t_N = pn r - w
        tP = w - kk - th * (r - kk); tN = pn * r - w
        hb = math.exp(-2 * tP * tP / (r - kk)) + math.exp(-2 * tN * tN / r)
        assert lp + ln <= hb + 1e-15
        worst = max(worst, lp + ln)
    print(f"S4: R={R} k={k} p={p} theta_max={thmax}: r={r}, cutoff w={w}; exact leakage <= {worst:.3e} for theta in "
          f"[0, theta_max] (Hoeffding bound respected at each theta)")


section1()
section2()
sections35([0b11111], 5, 400, "S3 (r = 5, one group)")
section3_separated()
sections35([0b000111, 0b111000], 6, 250, "S5 (r = 6, groups 3 + 3)")
sections35([0b00011, 0b01100, 0b10000], 5, 250, "S5 (r = 5, groups 2 + 2 + 1)")
section4()
print("all tests passed")
