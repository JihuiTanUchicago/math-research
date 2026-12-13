#!/usr/bin/env python3
"""Audit run 201 (pass 38). Independent Monte Carlo for the two STS rows of the table in Section 397.6 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md (never re-run by an auditor: note of run 120); m = 5 is an extra row.

Projective STS cubic P_m on the points of F2^m - 0: monomials x_a x_b x_(a+b).  M_h(j, k) = h(j xor k) for j != k.
  SPARSE-VDC functional (R574):  E 2^(-rank M_h[S,S]/2), S of density 2p, h a uniform subset of S.
  CUBIC-BIAS functional (R564):  E (1 - pi_0)^(sigma_h/2), h iid Bernoulli(s), sigma_h = rank M_h[supp h, all].
Author's values (200 samples): m = 6: 0.0641 and 0.725; m = 7: 0.000387 and 0.499.
Also checks STS-SIGMA (393.3) on every sample: sigma_h <= |S| - 1, with equality for odd |S|.
Usage: python3 audit_r1525_r1544_pass38_sts_mc.py [samples] [seed]
"""
import math, random, sys

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v:
            r += 1; low = v & -v
            rows = [w ^ v if w & low else w for w in rows]
    return r

def main():
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 201
    rnd = random.Random(seed)
    p = math.exp(-2); s = 2 * p * (1 - p); ps = p * p / (p * p + (1 - p) * (1 - p)); pi0 = 2 * ps * (1 - ps)
    print("p = %.6f, s = %.6f, pi_0 = %.7f, samples = %d, seed = %d" % (p, s, pi0, T, seed))
    for m in (5, 6, 7):
        N = (1 << m) - 1; pts = range(1, N + 1)
        a = []; b = []; bad = 0; odd = 0
        for _ in range(T):
            # SPARSE-VDC
            S = [j for j in pts if rnd.random() < 2 * p]
            h = set(j for j in S if rnd.random() < 0.5)
            rows = []
            for j in S:
                v = 0
                for i, k in enumerate(S):
                    if k != j and (j ^ k) in h: v |= 1 << i
                rows.append(v)
            a.append(2.0 ** (-rank(rows) / 2.0))
            # CUBIC-BIAS
            hh = set(j for j in pts if rnd.random() < s)
            rows = []
            for j in hh:
                v = 0
                for k in pts:
                    if k != j and (j ^ k) in hh: v |= 1 << k
                rows.append(v)
            sg = rank(rows); b.append((1 - pi0) ** (sg / 2.0))
            if hh:
                if sg > len(hh) - 1: bad += 1
                if len(hh) % 2 == 1:
                    odd += 1
                    if sg != len(hh) - 1: bad += 1
        def ms(x):
            mu = sum(x) / len(x); return mu, (sum((y - mu) ** 2 for y in x) / (len(x) - 1) / len(x)) ** 0.5
        print("m = %d, N = %d: SPARSE-VDC functional %.6f (se %.6f); CUBIC-BIAS functional %.4f (se %.4f); "
              "STS-SIGMA violations %d (odd supports checked: %d)" % ((m, N) + ms(a) + ms(b) + (bad, odd)))

main()
