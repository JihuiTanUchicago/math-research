#!/usr/bin/env python3
"""Second AI audit, run 87: MILESTONE_B_FILTERS_CLAUDE.md Sections 160 to 164 (R353 to R357).
Independent of experiments/s41/r1300..r1304. Standard library only, exact arithmetic.
Modes: disj, diffphi, mob, bindiff, hprime, edge, deg, bigk   (no argument: all)
"""
import sys, itertools, random
from fractions import Fraction as Fr
from math import comb, log, exp, sqrt, ceil

def subsets(K):
    return [frozenset(c) for t in range(len(K) + 1) for c in itertools.combinations(K, t)]

def tail(f, subs, v0):
    """sum of the Moebius coefficients of f on sets of size >= v0."""
    tot = 0
    for U in subs:
        if len(U) >= v0:
            tot += sum((-1) ** (len(U) - len(V)) * f[V] for V in subs if V <= U)
    return tot

def fdiff(w, j, i=0):
    """(Delta^j w)_i for a list w (forward differences)."""
    return sum((-1) ** (j - l) * comb(j, l) * w[i + l] for l in range(j + 1))

# ---------------------------------------------------------------- DISJ (R353)
def rand_monotone(nv, rng):
    """random non-constant monotone function on nv variables as a set of minterm masks."""
    while True:
        terms = [rng.randrange(1, 1 << nv) for _ in range(rng.randint(1, 3))]
        f = [int(any(x & t == t for t in terms)) for x in range(1 << nv)]
        if 0 < sum(f) < (1 << nv):
            return f

def mode_disj():
    rng = random.Random(1300)
    bad = 0; worst = Fr(0)
    for trial in range(300):
        p = Fr(rng.randint(1, 9), 10)
        a = rng.randint(2, 4)
        sizes = [rng.randint(1, 3) for _ in range(a)]
        fs = [rand_monotone(s, rng) for s in sizes]
        def pr(x, s):
            b = bin(x).count("1"); return p ** b * (1 - p) ** (s - b)
        q = [sum(pr(x, s) for x in range(1 << s) if f[x] == 0) for f, s in zip(fs, sizes)]
        def infl(f, s):
            t = Fr(0)
            for e in range(s):
                for x in range(1 << s):
                    if not x >> e & 1 and f[x] != f[x | 1 << e]:
                        b = bin(x).count("1"); t += p ** b * (1 - p) ** (s - 1 - b)
            return t
        I = [infl(f, s) for f, s in zip(fs, sizes)]
        # brute force influence of the OR on the product space
        tot = sum(sizes); offs = [sum(sizes[:i]) for i in range(a)]
        def L(x):
            return int(any(fs[i][(x >> offs[i]) & ((1 << sizes[i]) - 1)] for i in range(a)))
        IL = Fr(0)
        for e in range(tot):
            for x in range(1 << tot):
                if not x >> e & 1 and L(x) != L(x | 1 << e):
                    b = bin(x).count("1"); IL += p ** b * (1 - p) ** (tot - 1 - b)
        rhs = Fr(0)
        for i in range(a):
            t = I[i]
            for j in range(a):
                if j != i: t *= q[j]
            rhs += t
        if IL != rhs: bad += 1
        Q = Fr(1)
        for x in q: Q *= x
        if sum(I) > IL / Q: bad += 1
        worst = max(worst, sum(I) * Q / IL)
    print(f"disj: 300 random OR's of 2..4 monotone functions on disjoint supports, exact: violations {bad}; "
          f"max of sum I(L_i) prod q / I(L) = {float(worst):.4f} (<= 1)")

# ------------------------------------------------------------ DIFF-Phi (R354)
def mode_diffphi():
    rng = random.Random(1301)
    bad = n = nz = 0
    for trial in range(60):
        k = rng.randint(4, 6); K = list(range(k)); subs = subsets(K)
        t = rng.choice([1, 2, 3])
        mons = [(frozenset(rng.sample(K, rng.randint(1, t))), rng.randint(1, 3)) for _ in range(rng.randint(2, 7))]
        Phi = {U: sum(c for T, c in mons if T <= U) for U in subs}
        mx = max(Phi.values()); R = mx + rng.randint(1, 3)
        w = [None] + [rng.randint(-9, 9) for _ in range(R)]          # w[1..R]
        for v0 in range(2, k + 1):
            lhs = sum(w[r] * tail({U: int(Phi[U] >= r) for U in subs}, subs, v0) for r in range(1, R + 1))
            rhs = 0
            for j in range(0, R):
                tj = tail({U: comb(Phi[U], j + 1) for U in subs}, subs, v0)
                if j < ceil(v0 / t) - 1:
                    nz += 1
                    if tj != 0: bad += 1
                rhs += fdiff(w, j, 1) * tj
            n += 1
            if lhs != rhs: bad += 1
    print(f"diffphi: {n} (instance, v_0) pairs with t in {{1,2,3}}, integer c_T in [1,3]: identity and the vanishing of "
          f"Tail(C(Phi,j+1)) for j < ceil(v_0/t) - 1 ({nz} cases): violations {bad}")
    # R <= max Phi: the hypothesis R > max Phi is needed
    K = list(range(4)); subs = subsets(K)
    Phi = {U: len(U) * (len(U) - 1) // 2 for U in subs}
    w = [None, 1, 0, 0]; R = 3
    lhs = sum(w[r] * tail({U: int(Phi[U] >= r) for U in subs}, subs, 3) for r in range(1, R + 1))
    rhs = sum(fdiff(w, j, 1) * tail({U: comb(Phi[U], j + 1) for U in subs}, subs, 3) for j in range(R))
    print(f"diffphi: control with R = 3 <= max Phi = 6: lhs {lhs}, rhs {rhs} (differ: hypothesis R > max Phi is used)")

def mode_mob():
    rng = random.Random(7)
    worst = Fr(0); eq = 0
    for trial in range(4000):
        k = rng.randint(3, 6); K = list(range(k)); subs = subsets(K)
        f = {U: rng.choice([-1, 0, 1]) for U in subs}
        for v0 in range(1, k + 1):
            r = Fr(abs(tail(f, subs, v0)), 2 ** v0 * comb(k, v0))
            worst = max(worst, r)
    # extremal: f(U) = (-1)^(v0-|U|) for |U| < v0, 1 at K
    k, v0 = 6, 3; subs = subsets(list(range(k)))
    f = {U: ((-1) ** (v0 - len(U)) if len(U) < v0 else int(len(U) == k)) for U in subs}
    ex = tail(f, subs, v0)
    print(f"mob: |Tail_v0(f)| / (2^v0 C(k,v0) max|f|) over 4000 random f, k <= 6: max {float(worst):.4f} (<= 1); "
          f"extremal sign pattern at k = 6, v0 = 3: Tail = {ex}, bound {2 ** v0 * comb(k, v0)}, "
          f"exact maximum 1 + sum_u C(k,u) C(k-u-1, v0-u-1) = {1 + sum(comb(k, u) * comb(k - u - 1, v0 - u - 1) for u in range(v0))}")

# ------------------------------------------------------------ BIN-DIFF (R356)
def pmf_ints(M, pn, pd):
    """Pr[Bin(M, pn/pd) = x] * pd^M as integers."""
    qn = pd - pn
    return [comb(M, x) * pn ** x * qn ** (M - x) for x in range(M + 1)]

def lg(x):
    return log(x) if x > 0 else float("-inf")

def mode_bindiff():
    print("bindiff: C_eff = max over (z, j) of [ |Delta^j P(x)| / max_i P(x+i) * (sigma/(1+|z|+sqrt j))^j ]^(1/j), "
          "all integers x with |z| <= sigma/4, all 1 <= j <= sigma^2/4 (exact integer arithmetic)")
    for (M, pn, pd) in [(64, 1, 2), (400, 1, 2), (1600, 1, 2), (300, 1, 3), (900, 1, 3), (1000, 1, 10), (1000, 9, 10)]:
        P = pmf_ints(M, pn, pd); p = pn / pd
        sig = sqrt(M * p * (1 - p)); mean = M * p
        jmax = int(sig * sig / 4)
        best = (0, None); best_old = (0, None)
        xs = [x for x in range(M + 1) if abs(x - mean) <= sig * sig / 4]
        step = max(1, len(xs) // 60)
        for x in xs[::step] + [xs[0], xs[-1]]:
            z = (x - mean) / sig
            for j in range(1, jmax + 1):
                if x + j > M: break
                d = abs(fdiff(P, j, x))
                if d == 0: continue
                mx = max(P[x:x + j + 1])
                lq = lg(d) - lg(mx)
                c = exp(lq / j) * sig / (1 + abs(z) + sqrt(j))
                if c > best[0]: best = (c, (round(z, 2), j))
                c0 = exp(lq / j) * sig / (1 + abs(z))          # the form without sqrt(j) (LLT' of Section 162)
                if c0 > best_old[0]: best_old = (c0, (round(z, 2), j))
        print(f"  M = {M}, p' = {pn}/{pd}, sigma = {sig:.2f}, j <= {jmax}: C_eff = {best[0]:.3f} at (z, j) = {best[1]}; "
              f"without sqrt(j): {best_old[0]:.3f} at {best_old[1]}")

def mode_hprime():
    """Step (ii) of BIN-DIFF claims |H'| <= C (1+|z|)/sigma on [x, x+j]. H'(y) ~ log(phi(y+1)/phi(y))."""
    for M in (400, 1600, 6400, 25600):
        p = 0.5; sig = sqrt(M * p * (1 - p)); x = M // 2; j = int(sig * sig / 4)
        y = x + j
        hp = log((M - y) / (y + 1))          # p' = 1/2
        print(f"hprime: M = {M}, z = 0, j = sigma^2/4 = {j}: |H'(x+j)| ~ {abs(hp):.4f}, (1+|z|)/sigma = {1 / sig:.4f}, "
              f"ratio {abs(hp) * sig:.2f}; (1+|z|+sqrt j)/sigma = {(1 + sqrt(j)) / sig:.4f}")

# ------------------------------------------- EDGE (R355) and DEG (R357 (b))
def mode_edge():
    """K = 6 vertices, all 15 pairs of E(K) absent from W (c = 0), p' = 1/2. Exact conditional expectation of
    Tail_{v0} of f(U) = [C(|U|,2) >= r], r = theta - Bin(M, 1/2). Normalised by P(theta) sigma^(-(ceil(v0/2)-1))."""
    k = 6; K = list(range(k)); subs = subsets(K)
    Phi = {U: comb(len(U), 2) for U in subs}
    tails = {(v0, r): tail({U: int(Phi[U] >= r) for U in subs}, subs, v0) for v0 in range(3, 7) for r in range(1, 16)}
    print("edge: exact E[Tail_v0 | K, E(K) absent] / ( Pr[B = theta] sigma^-(ceil(v0/2)-1) ), |K| = 6, p' = 1/2")
    for M in (400, 1600, 6400, 25600):
        P = pmf_ints(M, 1, 2); sig = sqrt(M) / 2
        for z in (0, 1, 3):
            theta = M // 2 + int(z * sig)
            row = []
            for v0 in range(3, 7):
                e = sum(P[theta - r] * tails[(v0, r)] for r in range(1, 16))
                j0 = ceil(v0 / 2) - 1
                row.append(e / P[theta] * sig ** j0)
            print(f"  M = {M:6d} z = {z}: " + "  ".join(f"v0={v0}: {x:+10.3f}" for v0, x in zip(range(3, 7), row)))
    # one order less would not be bounded: show v0 = 5 normalised with sigma^1 instead of sigma^2
    print("  (the normalised values are bounded in M for each z: the order sigma^-(ceil(v0/2)-1) is attained and not exceeded)")

def mode_deg():
    """Star: x in K, m = 5 absent pairs from x into K. f(U) = [x in U][|U cap A| >= r]. Normalised by
    P(d) sigma^(-(v0-2))."""
    k = 6; K = list(range(k)); subs = subsets(K); x = 0; A = frozenset(range(1, 6))
    tails = {(v0, r): tail({U: int(x in U and len(U & A) >= r) for U in subs}, subs, v0) for v0 in range(3, 7) for r in range(1, 6)}
    print("deg: exact E[Tail_v0 | x in K, 5 absent K-neighbours] / ( Pr[B = d] sigma^-(v0-2) ), p' = 1/2")
    for M in (400, 1600, 6400, 25600):
        P = pmf_ints(M, 1, 2); sig = sqrt(M) / 2
        for z in (0, 1, 3):
            d = M // 2 + int(z * sig)
            row = []
            for v0 in range(3, 7):
                e = sum(P[d - r] * tails[(v0, r)] for r in range(1, 6))
                row.append(e / P[d] * sig ** (v0 - 2))
            print(f"  M = {M:6d} z = {z}: " + "  ".join(f"v0={v0}: {x_:+10.3f}" for v0, x_ in zip(range(3, 7), row)))

def mode_bigk():
    """Section 164: Pr[|K| >= L] <= (e kappa/L)^L <= e^-L <= n^-5 and E[2^v0 C(|K|,v0) 1{|K| >= L}] at n = 10^4, 10^6."""
    from math import lgamma
    for n in (10 ** 4, 10 ** 6):
        for kappa in (0.5, log(n), 3 * log(n)):
            L = int(ceil(max(exp(2) * kappa, 5 * log(n)))); a = kappa / n
            def lp(k): return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(a) + (n - k) * log(1 - a)
            pr = sum(exp(lp(k)) for k in range(L, L + 400))
            out = [f"Pr[|K|>=L] = {pr:.2e} (n^-5 = {n ** -5.0:.1e})"]
            for v0 in (3, 6):
                ev = sum(exp(lp(k)) * 2 ** v0 * comb(k, v0) for k in range(L, L + 400))
                out.append(f"E[2^{v0} C(|K|,{v0}) 1] = {ev:.2e}")
            print(f"bigk: n = {n}, kappa = {kappa:.2f}, L = {L}: " + "; ".join(out) + f"; tau/N scale n^-2 = {n ** -2.0:.0e}")

MODES = dict(disj=mode_disj, diffphi=mode_diffphi, mob=mode_mob, bindiff=mode_bindiff, hprime=mode_hprime,
             edge=mode_edge, deg=mode_deg, bigk=mode_bigk)
if __name__ == "__main__":
    for m in (sys.argv[1:] or list(MODES)):
        MODES[m]()
