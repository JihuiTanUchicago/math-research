#!/usr/bin/env python3
"""Audit run 197 (pass 28 on proofs/STATUS_ROUTE_B_CLAUDE.md, rounds 1325 to 1344).

Independent re-implementation (standard library only) of the objects of Sections 200, 202 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md and of the auditor Lemma LAYERS' (run 93):

  E_v = C(n, v) p^(C(v,2)),  t(n, p) = least t with E_t <= 1/n,
  T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v),  N = C(n, 2),
  v_c = largest v with T_u <= (ln n)^8 / N for all 5 <= u <= v.

Parts:
  table    the seven rows of the table of Section 202 (t, v_c, window) and new rows
  proofb   the two sub-ranges of step (b) of Lemma LAYERS': is the bound actually used below the threshold?
  chi2     exact identity sum_v T_v^2 = E[p^(-C(J,2))], J = |K cap K'| hypergeometric (rationals)
This program does not import or read the script of run 93.
"""
import sys
from math import lgamma, log, exp, floor, ceil, comb
from fractions import Fraction

def lff(n, v):
    # log of the falling factorial [n]_v, exact integers inside the logarithms (no cancellation for huge n)
    return sum(log(n - i) for i in range(v))

def lC(n, v):
    return lff(n, v) - lgamma(v + 1)

def lE(n, v, p):
    return lC(n, v) + v * (v - 1) / 2 * log(p)

def t_of(n, p):
    t = 2
    while lE(n, t, p) > -log(n):
        t += 1
    return t

def lT(n, k, v, p):
    # log T_v from the DEFINITION of Section 200 (falling factorials), not from identity (a)
    lk = lff(k, v)
    ln_ = lff(n, v)
    return -v * (v - 1) / 4 * log(p) + lk - 0.5 * (lgamma(v + 1) + ln_)

def thr(n):
    return 8 * log(log(n)) - (log(n) + log(n - 1) - log(2))

def v_c(n, k, p):
    th = thr(n)
    v = 4
    while v + 1 <= k and lT(n, k, v + 1, p) <= th:
        v += 1
    return v

def table():
    print("part table: p, n, t, k, v_c, window, layers, t - v_c, max |logT_def - log(C(k,v)/sqrt(E_v))|")
    rows = [(0.5, 1e4, 0), (0.5, 1e6, 0), (0.5, 1e9, 0), (0.5, 1e12, 0), (0.5, 1e12, 8), (0.6, 1e9, 0), (0.6, 1e12, 10)]
    expect = [(23, 23, 18), (35, 35, 30), (54, 54, 48), (73, 73, 67), (73, 81, 65), (71, 71, 65), (97, 107, 88)]
    bad = 0
    for (p, n, dk), ex in zip(rows, expect):
        n = int(n); t = t_of(n, p); k = t + dk; vc = v_c(n, k, p)
        dev = max(abs(lT(n, k, v, p) - (lC(k, v) - 0.5 * lE(n, v, p))) for v in range(2, k + 1))
        ok = (t, k, vc) == ex
        bad += not ok
        print("  %.1f %.0e t=%d k=%d v_c=%d window %d..%d (%d) t-v_c=%d dev=%.1e %s"
              % (p, n, t, k, vc, vc + 1, k, k - vc, t - vc, dev, "= author row" if ok else "DIFFERS from author row"))
    print("  rows differing from the table of Section 202:", bad)
    print("  new rows (not in the file): k = t + d and k = ceil((1 + eps) t)")
    worst = 0; viol = 0; cnt = 0
    for p in (0.3, 0.5, 0.6, 0.8):
        for e in (4, 6, 9, 12, 15, 20, 30, 50, 96):
            n = 10 ** e
            t = t_of(n, p)
            for k in sorted(set([t, t + 1, t + 2, t + 5, ceil(1.05 * t), ceil(1.1 * t), ceil(1.5 * t)])):
                vc = v_c(n, k, p); cnt += 1
                if vc > t - 1:
                    viol += 1
                worst = max(worst, t - vc)
                if (p, e) in ((0.5, 15), (0.5, 96), (0.8, 30)):
                    print("    p=%.1f n=1e%d t=%d k=%d v_c=%d layers=%d k-t+1=%d t-v_c=%d lnln n=%.1f"
                          % (p, e, t, k, vc, k - vc, k - t + 1, t - vc, log(log(n))))
    print("  %d settings: v_c > t - 1 in %d; max t - v_c = %d" % (cnt, viol, worst))

def proofb():
    print("part proofb: lower end 5 <= v <= floor(log_b n) of step (b) of Lemma LAYERS' (auditor, run 93)")
    print("  the text bounds T_v^2 by (k^3/sqrt n)^5 = k^15 n^(-5/2) and calls it below (ln n)^16/N^2")
    for p in (0.5, 0.6):
        b = 1 / p
        for e in (6, 12, 30, 96, 300):
            n = 10 ** e; t = t_of(n, p); k = t
            th2 = 2 * thr(n)
            text = 15 * log(k) - 2.5 * log(n)
            v1 = floor(log(n) / log(b))
            # true maximum of log T_v^2 on the range, and the repaired bounds
            tru = max(2 * lT(n, k, v, p) for v in range(5, v1 + 1))
            rep_small = 5 * (log(9) + 4 * log(b) + 2 * log(k) - log(n))           # 5 <= v <= 9: (9 b^4 k^2 / n)^5
            rep_large = 10 * (3 * log(k) - 0.5 * log(n))          # 10 <= v <= v1: (k^3 / sqrt n)^10
            ok_small = all(2 * lT(n, k, v, p) <= rep_small for v in range(5, min(9, v1) + 1))
            ok_large = all(2 * lT(n, k, v, p) <= rep_large for v in range(10, v1 + 1))
            print("  p=%.1f n=1e%d k=%d: ln threshold^2=%.1f | text bound %.1f (%s) | true max %.1f | repaired %.1f, %.1f (%s, valid: %s %s)"
                  % (p, e, k, th2, text, "below" if text <= th2 else "ABOVE threshold", tru, rep_small, rep_large,
                     "below" if max(rep_small, rep_large) <= th2 else "ABOVE threshold", ok_small, ok_large))
    print("  upper end v1 <= v <= t - 1 - J and the whole of (b): T_v <= (ln n)^8/N for 5 <= v <= t - C_1, t <= k <= (1+eps) t")
    viol = 0; cnt = 0
    for p in (0.3, 0.5, 0.6, 0.8):
        b = 1 / p
        for eps in (0.0, 0.1, 0.5):
            J = ceil(2 * (1 + eps) * log(4) / log(b)) + 6; C1 = J + 1
            for e in (4, 6, 9, 12, 20, 40, 96):
                n = 10 ** e; t = t_of(n, p)
                for k in sorted(set([t, (t + floor((1 + eps) * t)) // 2, floor((1 + eps) * t)])):
                    cnt += 1
                    if any(lT(n, k, v, p) > thr(n) for v in range(5, t - C1 + 1)):
                        viol += 1
                        print("    violation of (b): p=%.1f eps=%.1f n=1e%d t=%d k=%d C_1=%d" % (p, eps, e, t, k, C1))
    print("  %d settings, violations of statement (b): %d" % (cnt, viol))

def chi2():
    print("part chi2: exact, sum_(v=0..k) T_v^2 = E[b^(C(J,2))], J = |K cap K'|, K, K' independent uniform k-sets")
    bad = 0; cnt = 0
    for n in range(4, 15):
        for k in range(1, n + 1):
            for p in (Fraction(1, 2), Fraction(3, 5), Fraction(1, 3)):
                lhs = sum(Fraction(comb(k, v) ** 2, comb(n, v)) / p ** comb(v, 2) for v in range(0, k + 1))
                rhs = sum(Fraction(comb(k, j) * comb(n - k, k - j), comb(n, k)) / p ** comb(j, 2) for j in range(0, k + 1))
                # lhs counts all S inside E(U) for each v-set U; the true chi-square + 1 counts each S once
                cnt += 1
                if not (lhs >= rhs):
                    bad += 1
                # exact relation: lhs = sum_j Pr[J = j] sum_v C(j, v) b^(C(v,2))
                mid = sum(Fraction(comb(k, j) * comb(n - k, k - j), comb(n, k)) *
                          sum(comb(j, v) / p ** comb(v, 2) for v in range(0, j + 1)) for j in range(0, k + 1))
                if lhs != mid:
                    bad += 1
    print("  %d cases; failures of [sum_v T_v^2 = E sum_v C(J,v) b^(C(v,2)) >= E b^(C(J,2)) = 1 + chi^2]: %d" % (cnt, bad))

if __name__ == "__main__":
    parts = sys.argv[1:] or ["table", "proofb", "chi2"]
    for q in parts:
        {"table": table, "proofb": proofb, "chi2": chi2}[q]()
