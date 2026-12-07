#!/usr/bin/env python3
"""Second AI audit, run 85: MILESTONE_B_FILTERS_CLAUDE.md Sections 145 to 151 (R342 to R346).
Independent of experiments/s41/r1285..r1291. Standard library only.
Modes: csv, fd, geo, phi, comp, dep, lat, rho, osc   (no argument: all)
Polynomials in eps are dicts {degree: Fraction}; lambda = 1 + c*eps.
"""
import sys, itertools, random
from fractions import Fraction as Fr
from math import comb, exp, log, lgamma

def A(m, r, s):
    return sum((-1) ** (j - r) * comb(m, j) * comb(j - 1, r - 1) for j in range(max(s, r), m + 1))

def subsets(K):
    return [frozenset(c) for t in range(len(K) + 1) for c in itertools.combinations(K, t)]

def moebius(f, subs):
    """mu(U) = sum_{V inside U} (-1)^(|U|-|V|) f(V); f: dict frozenset -> number/poly-free number."""
    return {U: sum((-1) ** (len(U) - len(V)) * f[V] for V in subs if V <= U) for U in subs}

def tail(f, subs, v0):
    mu = moebius(f, subs)
    return sum(mu[U] for U in subs if len(U) >= v0)

# polynomial helpers
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0: del r[k]
    return r
def pmul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v != 0}
def ppow(p, n):
    r = {0: Fr(1)}
    for _ in range(n): r = pmul(r, p)
    return r
def val(p):
    return min(p) if p else 10 ** 9

def mode_csv():
    bad = n = 0
    for k in range(2, 8):
        K = list(range(k)); subs = subsets(K); x = 0
        for m in range(0, k):
            Ab = frozenset(range(1, m + 1))
            for r in range(1, m + 2):
                f = {U: int(x in U and len(U & Ab) >= r) for U in subs}
                mu = moebius(f, subs)
                # coefficient formula
                for U in subs:
                    V = U & Ab
                    exp_ = ((-1) ** (len(V) - r) * comb(len(V) - 1, r - 1)) if (U == V | {x} and len(V) >= r) else 0
                    if mu[U] != exp_: bad += 1
                for v0 in range(2, k + 1):
                    n += 1
                    if sum(mu[U] for U in subs if len(U) >= v0) != A(m, r, v0 - 1): bad += 1
    print(f"csv: (a) brute force |K| <= 7: {n} tails, mismatches {bad}")
    print("csv: A(8,r,4) =", [A(8, r, 4) for r in range(1, 9)], " A(8,r,6) =", [A(8, r, 6) for r in range(1, 9)])
    ok = all(sum(A(m, r, s) for r in range(1, m + 1)) == 0 for m in range(0, 40) for s in range(2, 15))
    print("csv: (b) sum_r A = 0 for m < 40, 2 <= s < 15:", ok)
    print("csv: s = 1 (v_0 = 2 in (a)): sum_r A(m,r,1) =", [sum(A(m, r, 1) for r in range(1, m + 1)) for m in range(1, 7)],
          "(= m, not 0: (b) and (c) need s >= 2, i.e. v_0 >= 3)")

def mode_fd():
    """Auditor identity: sum_r w_r A(m,r,s) = sum_{j=s}^m C(m,j) (Delta^(j-1) w)(1) for arbitrary weights;
    sum_r C(r-1,a) A(m,r,s) = C(m,a+1) [a+1 >= s]."""
    rng = random.Random(85); bad = n = 0
    for m in range(1, 14):
        for s in range(2, 10):
            w = [None] + [Fr(rng.randint(-9, 9), rng.randint(1, 5)) for _ in range(m)]
            lhs = sum(w[r] * A(m, r, s) for r in range(1, m + 1))
            D = lambda q: sum((-1) ** (q - i) * comb(q, i) * w[1 + i] for i in range(q + 1))
            rhs = sum(comb(m, j) * D(j - 1) for j in range(s, m + 1))
            n += 1; bad += lhs != rhs
            for a in range(0, m + 2):
                l2 = sum(comb(r - 1, a) * A(m, r, s) for r in range(1, m + 1))
                n += 1; bad += l2 != (comb(m, a + 1) if a + 1 >= s else 0)
    print(f"fd: finite-difference identity and binomial moments: {n} cases, mismatches {bad}")

def mode_geo():
    rng = random.Random(1285); n = bad = attained = nc = badc = 0
    for trial in range(140):
        k = rng.randint(4, 6); K = list(range(k)); subs = subsets(K)
        c = rng.randint(1, 3); C = rng.sample(K, c)
        Ab = {x: frozenset(y for y in K if y != x and rng.random() < 0.65) for x in C}
        if any(len(Ab[x]) == 0 for x in C): continue
        cs = {x: Fr(rng.choice([1, 2, -1, 3]), rng.choice([1, 2])) for x in C}
        ranges = [range(1, len(Ab[x]) + 1) for x in C]
        # weighted sum of f_r as polynomial-valued function
        F = {U: {} for U in subs}; F1 = {U: 0 for U in subs}
        for rv in itertools.product(*ranges):
            w = {0: Fr(1)}
            for x, r in zip(C, rv): w = pmul(w, ppow({0: Fr(1), 1: cs[x]}, r - 1))
            for U in subs:
                if any(x in U and len(U & Ab[x]) >= r for x, r in zip(C, rv)):
                    F[U] = padd(F[U], w); F1[U] += 1
        for v0 in range(2, k + 1):
            # tail polynomial, degree by degree
            degs = set(d for U in subs for d in F[U])
            T = {}
            for d in degs:
                t = tail({U: F[U].get(d, 0) for U in subs}, subs, v0)
                if t != 0: T[d] = t
            n += 1
            if val(T) < v0 - 2 * c: bad += 1
            if val(T) == max(0, v0 - 2 * c): attained += 1
            if v0 > 2 * c:
                nc += 1; badc += tail(F1, subs, v0) != 0
    print(f"geo: (b) valuation >= v_0 - 2k: {n} cases, violations {bad}, exponent attained in {attained}")
    print(f"geo: (c) unweighted sum of tails, v_0 > 2k: {nc} cases, nonzero {badc}")
    ok = True
    for lam in [Fr(3, 2), Fr(-2, 3), Fr(5), Fr(1)]:
        for m in range(1, 14):
            for s in range(2, 9):
                ok &= sum(lam ** (r - 1) * A(m, r, s) for r in range(1, m + 1)) == sum(comb(m, j) * (lam - 1) ** (j - 1) for j in range(s, m + 1))
    print("geo: (a) exact rationals:", ok)

def rand_phi(rng, K, nmon, t, cmax=2):
    return [(frozenset(rng.sample(K, rng.randint(1, t))), rng.randint(1, cmax)) for _ in range(nmon)]
def phi_val(P, U): return sum(c for T, c in P if T <= U)

def weighted(subs, Ps, h, lams, shift=None):
    """sum over r in prod [1, R_i] of prod lam_i^(r_i-1) h([Phi_i >= r_i]) as polynomial-valued function of U."""
    R = [max(phi_val(P, U) for U in subs) + 1 for P in Ps]
    F = {U: {} for U in subs}
    pw = [[ppow(l, r) for r in range(Ri + 1)] for l, Ri in zip(lams, R)]
    for rv in itertools.product(*[range(1, Ri + 1) for Ri in R]):
        w = {0: Fr(1)}
        for i, r in enumerate(rv): w = pmul(w, pw[i][r - 1])
        for U in subs:
            if h(tuple(int(phi_val(P, U) >= r) for P, r in zip(Ps, rv))):
                F[U] = padd(F[U], w)
    return F
def tail_poly(F, subs, v0):
    T = {}
    for d in set(d for U in subs for d in F[U]):
        t = tail({U: F[U].get(d, 0) for U in subs}, subs, v0)
        if t != 0: T[d] = t
    return T

def mode_phi():
    rng = random.Random(1287); n = bad = att = 0
    K = list(range(6)); subs = subsets(K)
    for trial in range(40):
        t = rng.choice([1, 2, 3]); P = rand_phi(rng, K, rng.randint(3, 7), t)
        F = weighted(subs, [P], lambda y: y[0], [{0: Fr(1), 1: Fr(1)}])
        for v0 in range(1, 7):
            T = tail_poly(F, subs, v0); pred = -(-v0 // t) - 1
            n += 1; bad += val(T) < pred; att += (val(T) == pred)
            if v0 > t and 0 in T: bad += 1
    print(f"phi: R344 valuation >= ceil(v_0/t) - 1 and zero at lambda = 1 for v_0 > t: {n} cases, violations {bad}, attained {att}")

def mode_comp():
    rng = random.Random(1288); n = bad = att = 0
    K = list(range(6)); subs = subsets(K)
    for trial in range(30):
        k = rng.choice([2, 2, 3]); t = rng.choice([1, 2])
        Ps = [rand_phi(rng, K, rng.randint(2, 4), t, cmax=1 if k == 3 else 2) for _ in range(k)]
        table = {y: rng.randint(0, 1) for y in itertools.product([0, 1], repeat=k)}   # arbitrary h, not nec. monotone
        lams = [{0: Fr(1), 1: Fr(rng.choice([1, 2, -1, 3]))} for _ in range(k)]
        F = weighted(subs, Ps, lambda y: table[y], lams)
        for v0 in range(1, 7):
            T = tail_poly(F, subs, v0); pred = max(0, -(-v0 // t) - k)
            n += 1; bad += val(T) < pred; att += (val(T) == pred)
            if v0 > k * t and 0 in T: bad += 1
    print(f"comp: R345 valuation >= ceil(v_0/t) - k, zero at lambda = 1 for v_0 > kt: {n} cases, violations {bad}, attained {att}")

def mode_dep():
    """Section 151: [Phi >= r] OR ([Phi >= r-1] AND [Psi >= r2]) with ONE weight variable r for the two linked thresholds.
    Not literally R345 (weights not independent). Check the valuation ceil(v_0/t) - 2 anyway, r from 1 to R."""
    rng = random.Random(1291); n = bad = 0; minslack = 99
    K = list(range(6)); subs = subsets(K)
    for trial in range(40):
        t = rng.choice([1, 2])
        P = rand_phi(rng, K, rng.randint(2, 5), t); Q = rand_phi(rng, K, rng.randint(2, 4), t)
        R1 = max(phi_val(P, U) for U in subs) + 1; R2 = max(phi_val(Q, U) for U in subs) + 1
        l1 = {0: Fr(1), 1: Fr(1)}; l2 = {0: Fr(1), 1: Fr(rng.choice([1, 2, -1]))}
        F = {U: {} for U in subs}
        for r in range(1, R1 + 1):
            for r2 in range(1, R2 + 1):
                w = pmul(ppow(l1, r - 1), ppow(l2, r2 - 1))
                for U in subs:
                    a = phi_val(P, U)
                    if a >= r or (a >= r - 1 and phi_val(Q, U) >= r2): F[U] = padd(F[U], w)
        for v0 in range(1, 7):
            T = tail_poly(F, subs, v0); pred = max(0, -(-v0 // t) - 2)
            n += 1; bad += val(T) < pred; minslack = min(minslack, val(T) - pred)
    print(f"dep: linked thresholds (r, r - 1) of Section 151: {n} cases, valuation below ceil(v_0/t) - 2 in {bad}; min slack {minslack}")

def mode_lat():
    import cmath
    ok = True; zeros = []; ratios = []
    for m in range(2, 15):
        for s in range(2, m + 1):
            mx = max(abs(A(m, r, s)) for r in range(1, m + 1))
            for q in range(2, 6):
                om = cmath.exp(2j * cmath.pi / q)
                cos = []
                for r0 in range(1, q + 1):
                    direct = sum(A(m, r, s) for r in range(r0, m + 1, q))
                    filt = sum(om ** (-l * (r0 - 1)) * sum(comb(m, j) * (om ** l - 1) ** (j - 1) for j in range(s, m + 1)) for l in range(q)) / q
                    ok &= abs(direct - filt) < 1e-6 * max(1, mx)
                    cos.append(direct)
                    if direct == 0: zeros.append((m, s, q, r0))
                ratios.append((max(abs(c) for c in cos) / mx, m, s, q))
    print("lat: (a) filter formula matches direct coset sums (m <= 14, q <= 5):", ok)
    print("lat: m=10, s=6, q=2 coset sums:", [sum(A(10, r, 6) for r in range(r0, 11, 2)) for r0 in (1, 2)], " max|A| =", max(abs(A(10, r, 6)) for r in range(1, 11)))
    print(f"lat: min / max of max|coset|/max|A| over the range: {min(ratios)[0]:.3f} at (m,s,q)={min(ratios)[1:]}, {max(ratios)[0]:.3f}")
    print(f"lat: single cosets with sum exactly 0: {len(zeros)}, e.g. {zeros[:6]}")
    allzero = [(m, s, q) for (_, m, s, q) in ratios if _ == 0]
    print("lat: (m,s,q) with ALL coset sums 0:", allzero)

def binom_weights(n, d, M):
    """exact w_r / w_1, w_r = C(n-1, d-r), r = 1..M"""
    N1 = n - 1; w = [None, Fr(1)]
    for r in range(1, M):
        k = d - r  # C(N1,k-1)/C(N1,k) = k/(N1-k+1)
        w.append(w[-1] * Fr(k, N1 - k + 1))
    return w

def mode_rho():
    print("rho: exact rational recomputation of r1286 (A) (same model: m ~ Bin(k-1,1/2), k ~ Poisson(ln n), w_r = P[Bin(n-1,1/2) = d-r])")
    def lbin(N, k): return lgamma(N + 1) - lgamma(k + 1) - lgamma(N - k + 1) - N * log(2)
    for n in [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]:
        kappa = log(n); N1 = n - 1; tl = 0.0; d = N1
        # start near the top: sum the upper tail downward
        d = N1; 
        # jump: terms above mean + 12 sd are negligible
        d = int(N1 / 2 + 12 * (N1 ** 0.5) / 2) + 1
        while True:
            t = exp(lbin(N1, d))
            if n * (tl + t) > 1: break
            tl += t; d -= 1
        d += 1
        w = binom_weights(n, d, 62)
        eps = float(w[2] / w[1]) - 1
        out = []
        for v0 in [5, 7]:
            s = v0 - 1; num = Fr(0); den = Fr(0)
            for k in range(1, 60):
                pk = exp(-kappa + k * log(kappa) - lgamma(k + 1))
                if pk < 1e-14: continue
                pk = Fr(pk)
                for m in range(0, k):
                    pm = Fr(comb(k - 1, m), 2 ** (k - 1))
                    for r in range(1, m + 1):
                        a = A(m, r, s); num += pk * pm * w[r] * a; den += pk * pm * w[r] * abs(a)
            out.append((v0, abs(float(num / den)), float(num / den) > 0))
        # fixed m = 8: pure order in eps
        fx = []
        for v0 in [5, 7]:
            s = v0 - 1; m = 8
            ea = sum(w[r] * A(m, r, s) for r in range(1, m + 1)); eabs = sum(w[r] * abs(A(m, r, s)) for r in range(1, m + 1))
            fx.append(float(ea / eabs))
        print(f"rho: n={n} d={d} lambda-1={eps:.4g}: " + "  ".join(f"v0={v}: rho={r:.4g} ({'+' if p else '-'})" for v, r, p in out)
              + f" | fixed m=8: E A/E|A| = {fx[0]:.4g} (v0=5), {fx[1]:.4g} (v0=7); /eps^(v0-2): {fx[0]/eps**3:.4g}, {fx[1]/eps**5:.4g}; kappa^2/n = {kappa**2/n:.3g}")

def mode_osc():
    """Ratios 1 + O(eps) alone do not give higher-order cancellation: w_r = 1 + eps (-1)^r."""
    for (m, s) in [(10, 6), (8, 4)]:
        for eps in [Fr(1, 10), Fr(1, 100)]:
            w = [None] + [1 + eps * (-1) ** r for r in range(1, m + 1)]
            ea = sum(w[r] * A(m, r, s) for r in range(1, m + 1)); eabs = sum(w[r] * abs(A(m, r, s)) for r in range(1, m + 1))
            g = sum((1 + 2 * eps) ** (r - 1) * A(m, r, s) for r in range(1, m + 1))
            print(f"osc: m={m} s={s} eps={float(eps)}: oscillating weights E A = {float(ea):.4g} (E|A| = {float(eabs):.4g}); geometric lambda = 1 + 2 eps: {float(g):.4g}")

MODES = dict(csv=mode_csv, fd=mode_fd, geo=mode_geo, phi=mode_phi, comp=mode_comp, dep=mode_dep, lat=mode_lat, rho=mode_rho, osc=mode_osc)
if __name__ == "__main__":
    for a in (sys.argv[1:] or list(MODES)): MODES[a]()
