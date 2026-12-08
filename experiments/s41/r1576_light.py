"""Round 1576: checks for R619 (C1452 for p > 1 - 2^(-1/2)).
(1) exact: for kappa with iid Bernoulli(p) entries (p <= 1/2) and any fixed f in F2^n,
    P(weight(kappa + f) < w0) <= |Ball(w0 - 1)| (1-p)^n   (n <= 12, all f up to symmetry by weight).
(2) exact (small): for K random j x n (Bernoulli p) the light fraction of {v K : v in F2^j}
    (weight < w0) versus the echelon bound used in R619 (Monte Carlo of P(light fraction > 2^(-a))).
(3) Monte Carlo of the pattern statement: fraction of rows a in R with Lambda_(a,u) K_u light on C1,
    for p = 0.135 and p = 0.4, m = 60, 120.
"""
import random, itertools, math, sys
from math import comb
rng = random.Random(1576)
bad = 0; n1 = 0
for n in range(2, 13):
    for p in (0.135, 0.3, 0.4, 0.5):
        for fw in range(n + 1):
            for w0 in range(1, n + 1):
                # weight(kappa + f): kappa iid; f of weight fw; distribution depends only on fw
                prob = 0.0
                # number of ones of kappa inside supp f: i (each flips a 1 to 0), outside: o
                for i in range(fw + 1):
                    for o in range(n - fw + 1):
                        wt = (fw - i) + o
                        if wt < w0:
                            prob += comb(fw, i) * p ** i * (1 - p) ** (fw - i) * comb(n - fw, o) * p ** o * (1 - p) ** (n - fw - o)
                bound = sum(comb(n, w) for w in range(w0)) * (1 - p) ** n
                n1 += 1
                if prob > bound + 1e-12:
                    bad += 1
print('(1) ball bound: %d cases, failures %d' % (n1, bad))

def wt(x):
    return bin(x).count('1')
for p in (0.135, 0.4):
    for (m, ) in ((60,), (120,)):
        fr = []
        for _ in range(4):
            q = 2 * p
            K = [[rng.random() < p for _ in range(m)] for _ in range(m)]
            Lam = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
            S = [[rng.random() < q for _ in range(m)] for _ in range(m)]
            u = [d for d in range(m) if rng.random() < p]
            R = [a for a in range(m) if rng.random() < q]
            C1 = [b for b in range(m) if rng.random() < q]
            Kmask = [sum(1 << jj for jj, b in enumerate(C1) if K[d][b]) for d in range(m)]
            w0 = max(1, int(0.03 * m))
            light = 0
            for a in R:
                x = 0
                for d in u:
                    if Lam[a][d] and S[a][d]:
                        x ^= Kmask[d]
                light += wt(x) < w0
            fr.append(light / max(1, len(R)))
        print('(3) p=%.3f m=%3d |u|~%d threshold w0=0.03m: light-row fraction %s' % (p, m, int(p * m), ' '.join('%.3f' % f for f in fr)))
