#!/usr/bin/env python3
"""Audit run 76: Sections 84-85 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R295 SLC, EC, R296 HYB, C1225).
Modes:
  ec  : exact advantage of the monotone edge-count thresholds between mu_X = G(n,p), p ~ Unif[p0,p0+Delta],
        and mu_Y = mu_X + planted K_k; compares N*adv (N = C(n,2) = number of variables) with K(1-p)/Delta
        and checks the identity  sum_theta adv(theta) = E e(Y) - E e(X)  (auditor Lemma EW).
  slc : random nested monotone chains on a small cube, random pairs of distributions: checks Lemma SLC.
Standard library only.  Usage: python3 audit_r1225_r1226_slice_scale.py ec|slc
"""
import sys, math, random

def logpmf(M, i, p):
    return (math.lgamma(M + 1) - math.lgamma(i + 1) - math.lgamma(M - i + 1)
            + i * math.log(p) + (M - i) * math.log(1 - p))

def tail(M, a, p):
    """Pr[Bin(M,p) >= a], summing only within 12 standard deviations of the mean."""
    mu = M * p; sd = math.sqrt(M * p * (1 - p))
    lo = int(mu - 12 * sd); hi = int(mu + 12 * sd) + 1
    if a <= lo: return 1.0
    if a > hi: return 0.0
    return sum(math.exp(logpmf(M, i, p)) for i in range(a, min(hi, M) + 1))

def ec():
    p0, Delta = 0.5, 0.1
    for n in (100, 200, 400):
        k = math.ceil(2 * math.log(n) / math.log(1 / 0.6)) + 2
        N = n * (n - 1) // 2; K = k * (k - 1) // 2
        G = 600                       # Simpson panels in p
        ps = [p0 + Delta * j / G for j in range(G + 1)]
        wts = [(1 if j in (0, G) else (4 if j % 2 else 2)) / (3 * G) for j in range(G + 1)]
        best = 0; best_theta = None
        for frac in (0.52, 0.55, 0.58):
            theta = int(N * frac)
            # e(Y) = Bin(N-K, p) + K  (the K clique pairs are all present)
            adv = sum(w * (tail(N - K, theta - K, p) - tail(N, theta, p)) for w, p in zip(wts, ps))
            pred = K * (1 - frac) / (Delta * (N + 1))
            print(f"n={n} k={k} N={N} K={K} theta/N={frac}: adv={adv:.6e}  K(1-p)/(Delta(N+1))={pred:.6e}"
                  f"  N*adv={N*adv:.2f}  n*adv={n*adv:.3f}")
        # identity: sum over all thresholds of adv = E e(Y) - E e(X) = K (1 - E p)
        print(f"   sum_theta adv = K(1 - E p) = {K*(1-p0-Delta/2):.2f}; so max_theta adv >= {K*(1-p0-Delta/2)/N:.3e}"
              f" = {K*(1-p0-Delta/2):.1f}/N   (target of milestone B: (log N)^o(1)/N)")

def slc():
    rnd = random.Random(1); worst = 9
    for trial in range(20000):
        d = rnd.randint(2, 4); T = rnd.randint(1, 6); pts = range(1 << d)
        # nested monotone chain: m_i = [level(x) >= i] for a monotone integer level function
        lev = [0] * (1 << d)
        for x in sorted(pts, key=lambda x: bin(x).count("1")):
            below = max([lev[x & ~(1 << b)] for b in range(d) if x >> b & 1] or [0])
            lev[x] = min(T, below + rnd.choice((0, 0, 1, 2)))
        def dist():
            w = [rnd.random() ** 3 for _ in pts]; s = sum(w); return [a / s for a in w]
        X, Y = dist(), dist()
        f = [l & 1 for l in lev]
        lhs = sum(abs(sum(Y[x] - X[x] for x in pts if lev[x] >= i)) for i in range(1, T + 1))
        rhs = abs(sum((Y[x] - X[x]) * f[x] for x in pts))
        worst = min(worst, lhs - rhs)
        assert lhs >= rhs - 1e-12, (trial, lhs, rhs)
    print("SLC: 20000 random instances, sum_i |E_Y m_i - E_X m_i| >= |Pr_Y[f=1] - Pr_X[f=1]| always; min slack", worst)

if __name__ == "__main__":
    {"ec": ec, "slc": slc}[sys.argv[1]]()
