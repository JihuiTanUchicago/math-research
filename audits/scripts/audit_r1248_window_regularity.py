#!/usr/bin/env python3
"""Audit run 79, second part: MILESTONE_B_FILTERS_CLAUDE.md Section 108 (Lemma WR, Theorem SST, R310).
Standard library only (decimal, 70 digits).  Family of r1248: g = [B fixed star pairs] AND [at least t of the other M - B].
For each case: N|defect| / core (C = 1) and sup phi'/phi'(p) as in r1248; in addition
  C_obs = sup over the window of |phi''| q(1-q) / (sqrt(M) phi' sqrt(log(eM/phi')))      (the PL1 quotient)
  WR with C := C_obs:  phi'(q) <= phi'(p) exp(2 eta sqrt(u(p)) + eta^2), eta = C_obs sqrt(M) len / (2 sigma_*^2)
  STAR (a): |defect| <= (1/2) a (1-a) (q1-p')^2 sup |phi''|.
Usage: python3 audit_r1248_window_regularity.py [n kappa p' ...]"""
import sys
from decimal import Decimal as D, getcontext
getcontext().prec = 70
E = D(1).exp()
def tails(m, t, q):
    """T = Pr[Bin(m,q) >= t], T', T''."""
    if t <= 0: return D(1), D(0), D(0)
    term = (1 - q) ** m; T = D(0); r = q / (1 - q)
    lo = None
    for k in range(m + 1):
        if k >= t: T += term
        if k == t - 1: lo = term                    # C(m,t-1) q^(t-1) (1-q)^(m-t+1)
        term = term * (m - k) / (k + 1) * r
    T1 = lo * (m - t + 1) / (1 - q)                  # m C(m-1,t-1) q^(t-1) (1-q)^(m-t)
    T2 = T1 * (D(t - 1) / q - D(m - t) / (1 - q))
    return T, T1, T2
def phis(M, B, t, q):
    T, T1, T2 = tails(M - B, t, q)
    f = q ** B * T
    f1 = (B * q ** (B - 1) * T if B else 0) + q ** B * T1
    f2 = (B * (B - 1) * q ** (B - 2) * T if B > 1 else 0) + (2 * B * q ** (B - 1) * T1 if B else 0) + q ** B * T2
    return f, f1, f2
def run(n, kappa, pp, G=32):
    M = n - 1; a = D(kappa) / n; N = D(n) * (n - 1) / 2
    p = pp + (1 - pp) * a * a; q1 = pp + (1 - pp) * a
    Bs = [0, 1, 2, 5, 20]
    ts = sorted({max(0, int(round(float(pp * (M - b) + z * (pp * (1 - pp) * (M - b)).sqrt())))) for b in Bs
                 for z in [-6, -4, -3, -2, -1, 0, 1, 2, 3, 4, 6, 8, 12]} | {M - 20, M - 25})
    grid = [pp + (q1 - pp) * k / G for k in range(G + 1)] + [p]
    s2 = min(q * (1 - q) for q in grid); length = max(q1 - p, p - pp)
    worst = (0,); worstW = (0,); cmax = (0,); wrmax = (D(-10**9),); starmax = (0,); cnt = 0
    for B in Bs:
        for t in ts:
            if t > M - B: continue
            f_p, d1, _ = phis(M, B, t, p)
            if d1 < D(10) ** -30: continue
            vals = [phis(M, B, t, q) for q in grid]
            defect = (1 - a) * vals[0][0] + a * vals[G][0] - f_p
            u = lambda x: (E * M / x).ln()
            core = D(kappa) ** 3 * (1 - pp) ** 2 * d1 * u(d1).sqrt() / (4 * p * (1 - p) * D(n).sqrt())
            r = N * abs(defect) / core; sw = max(v[1] for v in vals) / d1
            C = max(abs(v[2]) * q * (1 - q) / (D(M).sqrt() * v[1] * u(v[1]).sqrt()) for v, q in zip(vals, grid))
            eta = C * D(M).sqrt() * length / (2 * s2)
            slack = sw.ln() - (2 * eta * u(d1).sqrt() + eta * eta)          # must be <= 0 (up to grid error in C)
            star = abs(defect) / (a * (1 - a) * (q1 - pp) ** 2 * max(abs(v[2]) for v in vals) / 2)
            cnt += 1
            if r > worst[0]: worst = (r, B, t)
            if sw > worstW[0]: worstW = (sw, B, t)
            if C > cmax[0]: cmax = (C, B, t)
            if slack > wrmax[0]: wrmax = (slack, B, t, sw, eta, u(d1))
            if star > starmax[0]: starmax = (star, B, t)
    f = lambda x: "%.4g" % float(x)
    print("n=%d kappa=%d p'=%s (%d cases): max N|defect|/core = %s at (%d,%d); max sup phi'/phi'(p) = %s at (%d,%d); "
          "max C_obs = %s at (%d,%d); WR with C_obs: max of log(sup phi'/phi'(p)) - (2 eta sqrt u + eta^2) = %s at (%d,%d) "
          "[there sup ratio %s, eta %s, u(p) %s]; STAR (a): max |defect| / bound = %s"
          % (n, kappa, pp, cnt, f(worst[0]), worst[1], worst[2], f(worstW[0]), worstW[1], worstW[2], f(cmax[0]), cmax[1], cmax[2],
             f(wrmax[0]), wrmax[1], wrmax[2], f(wrmax[3]), f(wrmax[4]), f(wrmax[5]), f(starmax[0])), flush=True)
if __name__ == "__main__":
    args = sys.argv[1:]
    cases = [(int(args[i]), int(args[i + 1]), D(args[i + 2])) for i in range(0, len(args), 3)] or \
            [(200, 10, D('0.5')), (200, 30, D('0.25')), (1000, 10, D('0.5')), (1000, 30, D('0.25'))]
    for c in cases: run(*c)
