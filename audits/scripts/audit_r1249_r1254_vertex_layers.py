#!/usr/bin/env python3
"""Auditor script (run 80): MILESTONE_B_FILTERS Sections 109 to 114 (rounds 1249 to 1254).
Standard library only.  Modes: exp, uexp, jensen, monl, cid, cidv0, f178, f180 (default: all).
Independent of experiments/s41/r1249..r1254."""
import sys, math, random, itertools
from math import comb, lgamma, log, exp, sqrt

n = 5
V = range(n)
PAIRS = [(u, v) for u in V for v in V if u < v]
NE = len(PAIRS)
IDX = {e: i for i, e in enumerate(PAIRS)}
FULL = 1 << NE

def bits(S): return [i for i in range(NE) if S >> i & 1]
def span(S):
    vs = set()
    for i in bits(S): vs.update(PAIRS[i])
    return vs
def components_ok(S):
    """every connected component of the graph S has >= 2 edges"""
    es = [PAIRS[i] for i in bits(S)]
    for (u, v) in es:
        if sum(1 for (x, y) in es if {x, y} & {u, v}) < 2: return False   # isolated edge
    return True

def mono_funcs(rng):
    def from_terms(terms): return [1 if any(x & t == t for t in terms) else 0 for x in range(FULL)]
    fs = {}
    tri = [sum(1 << IDX[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(V, 3)]
    k4 = [sum(1 << IDX[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(V, 4)]
    fs['triangle'] = from_terms(tri); fs['K4'] = from_terms(k4)
    fs['edges>=5'] = [1 if bin(x).count('1') >= 5 else 0 for x in range(FULL)]
    def deg(x, v): return sum(1 for i in bits(x) if v in PAIRS[i])
    fs['maxdeg>=3'] = [1 if max(deg(x, v) for v in V) >= 3 else 0 for x in range(FULL)]
    for j in range(6):
        terms = [sum(1 << i for i in rng.sample(range(NE), rng.randint(1, 4))) for _ in range(rng.randint(1, 5))]
        fs['dnf%d' % j] = from_terms(terms)
    fs['and_all'] = [1 if x == FULL - 1 else 0 for x in range(FULL)]
    return fs

def fourier(f, p):
    """p-biased coefficients ghat(S) = E_p[f chi_S], chi_e = (x_e - p)/sigma"""
    s = sqrt(p * (1 - p)); a = [float(x) for x in f]
    for i in range(NE):
        b = 1 << i
        for x in range(FULL):
            if not x & b:
                f0, f1 = a[x], a[x | b]
                a[x] = (1 - p) * f0 + p * f1
                a[x | b] = s * (f1 - f0)
    return a

def prob(f, q):
    """E f under product measure with pair densities q[i]"""
    a = [float(x) for x in f]
    for i in range(NE):
        b = 1 << i
        for x in range(FULL):
            if not x & b: a[x] = (1 - q[i]) * a[x] + q[i] * a[x | b]
    return a[0]

def planted(f, pp, a):
    tot = 0.0
    for xi in itertools.product((0, 1), repeat=n):
        w = 1.0
        for b in xi: w *= a if b else 1 - a
        q = [pp + (1 - pp) * xi[u] * xi[v] for (u, v) in PAIRS]
        tot += w * prob(f, q)
    return tot

def moments(pp, a):
    m = [0.0] * FULL
    for xi in itertools.product((0, 1), repeat=n):
        w = 1.0
        for b in xi: w *= a if b else 1 - a
        d = [(1 - pp) * (xi[u] * xi[v] - a * a) for (u, v) in PAIRS]
        pr = [1.0] * FULL
        for x in range(1, FULL):
            lb = (x & -x).bit_length() - 1
            pr[x] = pr[x & (x - 1)] * d[lb]
        for x in range(FULL): m[x] += w * pr[x]
    return m

def mode_exp():
    rng = random.Random(1249)
    fs = mono_funcs(rng)
    worst = 0.0
    for pp, a in ((0.3, 0.1), (0.5, 0.3), (0.25, 0.02)):
        p = pp + (1 - pp) * a * a; s = sqrt(p * (1 - p))
        m = moments(pp, a)
        # vanishing and moment bound
        bad_van = max(abs(m[S]) for S in range(1, FULL) if not components_ok(S))
        ratio = max(abs(m[S]) / ((2 * (1 - pp)) ** len(bits(S)) * a ** len(span(S))) for S in range(1, FULL))
        cher = (1 - pp) ** 2 * (a ** 3 - a ** 4); tr = (1 - pp) ** 3 * (a ** 3 - 3 * a ** 5 + 2 * a ** 6)
        S_ch = (1 << IDX[(0, 1)]) | (1 << IDX[(0, 2)]); S_tr = S_ch | (1 << IDX[(1, 2)])
        print('p\'=%g a=%g: max |m(S)| on sets with a single-edge component = %.2e; max |m|/((2(1-p\'))^|S| a^v) = %.4f; '
              'cherry %.3e (formula %.3e), triangle %.3e (formula %.3e)' % (pp, a, bad_van, ratio, m[S_ch], cher, m[S_tr], tr))
        for name, f in fs.items():
            gh = fourier(f, p)
            defect = planted(f, pp, a) - prob(f, [p] * NE)
            series = sum(gh[S] * s ** (-len(bits(S))) * m[S] for S in range(1, FULL))
            # D_2 by star second derivatives (finite differences of exact probabilities)
            D2 = 0.0; h = 1e-3
            for v in V:
                def phi(q):
                    return prob(f, [q if v in PAIRS[i] else p for i in range(NE)])
                D2 += (phi(p + h) - 2 * phi(p) + phi(p - h)) / h ** 2
            D2 *= 0.5 * (1 - pp) ** 2 * a ** 3 * (1 - a)
            D2f = sum(gh[S] * s ** -2 * m[S] for S in range(FULL) if len(bits(S)) == 2 and len(span(S)) == 3)
            D3f = sum(gh[S] * s ** -3 * m[S] for S in range(FULL) if len(bits(S)) == 3 and len(span(S)) == 3)
            # ghat(S+e) = sigma hhat_e(S)
            e = 3; he = [f[x | 1 << e] - f[x & ~(1 << e)] for x in range(FULL)]
            hh = fourier(he, p)
            idd = max(abs(gh[S | 1 << e] - s * hh[S]) for S in range(FULL) if not S >> e & 1)
            idd2 = max(abs(hh[S]) for S in range(FULL) if S >> e & 1)
            worst = max(worst, abs(defect - series), abs(D2 - D2f) / max(1e-300, abs(D2f)) if abs(D2f) > 1e-9 else 0, idd, idd2)
            print('   %-10s defect %+.6e series %+.6e | D2 %+.4e (Fourier %+.4e) D3 %+.4e (D2+D3)/defect %s' %
                  (name, defect, series, D2, D2f, D3f, ('%.4f' % ((D2f + D3f) / defect)) if abs(defect) > 1e-14 else 'n/a'))
    print('worst discrepancy (EXP identity abs, D2 relative, pivot identity):', worst)

def mode_uexp():
    rng = random.Random(1251)
    fs = mono_funcs(rng)
    pp, a = 0.3, 0.07
    p = pp + (1 - pp) * a * a; sp = sqrt(pp * (1 - pp))
    worst = 0.0
    for name, f in fs.items():
        gh = fourier(f, pp)
        psi = {}
        for K in range(1 << n):
            q = [1.0 if (K >> u & 1 and K >> v & 1) else pp for (u, v) in PAIRS]
            psi[K] = prob(f, q)
        dps = {}
        for U in range(1 << n):
            t = 0.0; sub = U
            while True:
                t += (-1) ** (bin(U).count('1') - bin(sub).count('1')) * psi[sub]
                if sub == 0: break
                sub = (sub - 1) & U
            dps[U] = t
        dfo = [0.0] * (1 << n)
        for S in range(FULL):
            U = sum(1 << v for v in span(S))
            dfo[U] += gh[S] * ((1 - pp) / sp) ** len(bits(S))
        d1 = max(abs(dps[U] - dfo[U]) for U in range(1 << n))
        L = [0.0] * (n + 1)
        for U in range(1 << n): L[bin(U).count('1')] += a ** bin(U).count('1') * dps[U]
        pl = planted(f, pp, a)
        phip = sum(gh[1 << i] for i in range(NE)) / sp
        br = a * a * (1 - pp) * phip - (prob(f, [p] * NE) - prob(f, [pp] * NE))
        defect = pl - prob(f, [p] * NE)
        d2 = abs(pl - sum(L)); d3 = abs(defect - (br + sum(L[3:])))
        mx = max(abs(dps[U]) / 2 ** bin(U).count('1') for U in range(1 << n))
        worst = max(worst, d1, d2, d3)
        print('   %-10s Mobius vs Fourier %.1e; sum_v L_v vs planted %.1e; defect split %.1e; L_1 = %.1e; max |Dpsi(U)|/2^|U| = %.3f; bracket %.3e'
              % (name, d1, d2, d3, L[1], mx, br))
    print('worst discrepancy:', worst)

def mode_jensen():
    rng = random.Random(1250); worst = 0.0; viol_plain = 0
    for trial in range(20000):
        N = rng.choice((3, 10, 50, 300)); s = rng.choice((0.5, 1, 2, 3.5, 7, 15))
        scale = 10 ** rng.uniform(-12, 0)
        x = [min(1.0, scale * 10 ** rng.uniform(-6, 0)) if rng.random() < 0.7 else rng.random() for _ in range(N)]
        I = sum(x)
        lhs = sum(t * log(math.e / t) ** s for t in x)
        rhs = I * (log(math.e * N / I) + s) ** s
        worst = max(worst, lhs / rhs)
        if lhs > I * log(math.e * N / I) ** s * (1 + 1e-12): viol_plain += 1
    print('max of sum x log^s(e/x) / (I (log(eN/I) + s)^s) over 20000 random vectors: %.6f (must be <= 1)' % worst)
    print('same vectors violating the plain Jensen form without "+ s": %d (expected > 0 for s > 2: F_s is not concave near 1)' % viol_plain)

def mode_monl():
    worst = 0.0; signed_fail = 0; cases = 0; neg_beats = 0
    for x in range(3, 13):
        C = comb(x, 2)
        for pp in (0.05, 0.25, 0.5, 0.75, 0.95):
            for a in (0.001, 0.01, 0.1, 0.3, 0.6, 0.9):
                pr = [comb(x, j) * a ** j * (1 - a) ** (x - j) for j in range(x + 1)]
                EK = sum(pr[j] * pp ** (C - comb(j, 2)) for j in range(x + 1))
                # layers from the formula of (a): L_v = a^v C(x,v) sum_j C(v,j) (-1)^(v-j) p'^(C - C(j,2))
                L = [a ** v * comb(x, v) * sum(comb(v, j) * (-1) ** (v - j) * pp ** (C - comb(j, 2)) for j in range(v + 1))
                     for v in range(x + 1)]
                assert abs(sum(L) - EK) < 1e-9 and abs(L[1]) < 1e-15 and abs(L[0] - pp ** C) < 1e-15
                assert abs(sum(L[2:]) - (EK - pp ** C)) < 1e-9
                hi = sum(L[3:]); p3 = sum(pr[3:]); cases += 1
                worst = max(worst, abs(hi) / (comb(x, 3) * a ** 3))
                if hi > p3 + 1e-12: signed_fail += 1
                if abs(hi) > p3 + 1e-12: neg_beats += 1
    print('MONL (c): %d cases; max |sum_{v>=3} L_v| / (C(x,3) a^3) = %.4f (claim <= 1); signed sum > Pr[|X cap K| >= 3]: %d cases; '
          '|sum| > Pr[>= 3] (negative sums): %d cases' % (cases, worst, signed_fail, neg_beats))

def mode_cid():
    # exact law of v(F(W)) for a clique indicator on x vertices, x <= 5
    for x in (3, 4, 5):
        prs = [(u, v) for u in range(x) for v in range(x) if u < v]
        for pp in (0.25, 0.5, 0.8):
            dist = [0.0] * (x + 1)
            for W in range(1 << len(prs)):
                miss = [prs[i] for i in range(len(prs)) if not W >> i & 1]
                v = len(set(t for e in miss for t in e))
                k = bin(W).count('1')
                dist[v] += pp ** k * (1 - pp) ** (len(prs) - k)
            ok = all(dist[v] <= comb(x, v) * pp ** (comb(x, 2) - comb(v, 2)) + 1e-12 for v in range(2, x + 1))
            print('   x=%d p\'=%g: Pr[v(F)=v], v=2..x: %s ; bound holds: %s' % (x, pp, ' '.join('%.4f/%.4f' % (dist[v], comb(x, v) * pp ** (comb(x, 2) - comb(v, 2))) for v in range(2, x + 1)), ok))
    for pp in (0.25, 0.5, 0.75, 0.9):
        def B(v): return max(exp(lgamma(xx + 1) - lgamma(v + 1) - lgamma(xx - v + 1) + (comb(xx, 2) - comb(v, 2)) * log(pp)) for xx in range(v, 40 * v + 400))
        v1 = next(v for v in range(2, 400) if all(B(w) <= 1 + 1e-12 for w in range(v, v + 60)))
        print('   p\'=%g: B_v = 1 for all v >= %d (checked 60 further values); max_v B_v = %.3f' % (pp, v1, max(B(v) for v in range(2, v1 + 1))))

def ln_binom_tail(nn, q, t):
    """ln Pr[Bin(nn, q) >= t], exact sum in logs (t far above the mean or not)"""
    terms = []
    j = t
    lq, l1 = log(q), math.log1p(-q)
    prev = None
    while j <= nn:
        lt = lgamma(nn + 1) - lgamma(j + 1) - lgamma(nn - j + 1) + j * lq + (nn - j) * l1
        terms.append(lt)
        if len(terms) > 5 and lt < max(terms) - 60: break
        j += 1
    mx = max(terms)
    return mx + log(sum(exp(u - mx) for u in terms))

def mode_f178():
    for p in (0.5, 0.25):
        for nn in (10 ** 3, 10 ** 4, 10 ** 6, 10 ** 9, 10 ** 12):
            N = nn * (nn - 1) / 2
            t = 2
            while lgamma(nn + 1) - lgamma(t + 1) - lgamma(nn - t + 1) + comb(t, 2) * log(p) > -log(nn): t += 1
            def kmax(target_ln):
                lo, hi = 1e-6, float(t) * 3
                for _ in range(80):
                    mid = (lo + hi) / 2
                    if ln_binom_tail(nn, mid / nn, t) <= target_ln: lo = mid
                    else: hi = mid
                return lo
            k1 = kmax(-log(N))          # author's normalisation: N Pr <= 1
            k2 = kmax(log(1 / nn + 1 / N))    # what the argument forces with tau = 1: Pr <= tau/N + 1/n
            half = exp(ln_binom_tail(nn, t / nn, t))
            # influence of CLIQUE_t at p: I <= C(t,2) E#K_t / p
            I = comb(t, 2) / p * exp(lgamma(nn + 1) - lgamma(t + 1) - lgamma(nn - t + 1) + comb(t, 2) * log(p))
            print('   p=%g n=%.0e: t=%d; kappa_max/t = %.4f (N Pr <= 1), %.4f (Pr <= 1/n + 1/N, the forced constraint); '
                  'Pr[Bin(n, t/n) >= t] = %.3f; I(CLIQUE_t) <= %.2e' % (p, nn, t, k1 / t, k2 / t, half, I))

def mode_f180():
    for p in (0.5, 0.25):
        for nn in (1e6, 1e12, 1e24, 1e48):
            N = nn * (nn - 1) / 2; le = 3 * log(N)
            best = min((2 * (lgamma(l + 1) + l * log(2 * le / p)) + (l + 1) * log(p), l) for l in range(1, 4001))
            print('   p=%g n=%.0e: min_l ln(L^2 p^(l+1)) = %.2f at l = %d (L = l! (2 ln(1/eps)/p)^l, eps = N^-3)' % (p, nn, best[0], best[1]))

def mode_cidv0():
    """least v0 with N L sum_{v >= v0} B_v (kappa/n)^v <= 1 (compare experiments/s41/r1253_out.txt), x up to 6t"""
    for pp in (0.5, 0.25):
        for nn in (1e4, 1e6, 1e9, 1e12):
            N = nn * (nn - 1) / 2
            t = 2
            while lgamma(nn + 1) - lgamma(t + 1) - lgamma(nn - t + 1) + comb(t, 2) * log(pp) > -log(nn): t += 1
            def lB(v): return max(lgamma(x + 1) - lgamma(v + 1) - lgamma(x - v + 1) + (comb(x, 2) - comb(v, 2)) * log(pp) for x in range(v, 6 * t + 1))
            out = []
            for kap in (t, 3 * t):
                for c in (1, 2):
                    terms = [lB(v) + v * log(kap / nn) for v in range(2, 6 * t + 1)]
                    v0 = next(v0 for v0 in range(2, 6 * t) if log(N) * (1 + c) + log(sum(exp(u) for u in terms[v0 - 2:])) <= 0)
                    out.append('kappa=%d L=N^%d: v0=%d' % (kap, c, v0))
            print('   p\'=%g n=%.0e t=%d: %s' % (pp, nn, t, '; '.join(out)))

MODES = dict(cidv0=mode_cidv0, exp=mode_exp, uexp=mode_uexp, jensen=mode_jensen, monl=mode_monl, cid=mode_cid, f178=mode_f178, f180=mode_f180)
if __name__ == '__main__':
    for mname in (sys.argv[1:] or list(MODES)):
        print('== mode', mname); MODES[mname]()
