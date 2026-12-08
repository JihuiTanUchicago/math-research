"""Round 1560: exact small-case check of R603 INDUCED-DELETION and CODEGREE-INDUCED.

For a matching M of a cubic P (3-sets), X2/X3 = monomials inside V(M), not in M,
meeting exactly 2/3 edges of M. Claims:
  nu_ind(P) >= max_rho (rho m - rho^2 X2 - rho^3 X3)        (INDUCED-DELETION)
  nu_ind(P) >= (5/18) sqrt(m / D2) - 1/3                    (CODEGREE-INDUCED)
with D2 the maximum codegree.  Also exhibits random dense cubics with nu_ind = 1.
"""
import itertools, math, random
from r1560_adversarial import triples, nu_ind

def stats(P, M):
    V = 0
    for e in M:
        V |= e
    X2 = X3 = 0
    for g in P:
        if g in M or g & ~V:
            continue
        j = sum(1 for e in M if g & e)
        if j == 2: X2 += 1
        elif j == 3: X3 += 1
    return X2, X3

def codeg(P, N):
    c = {}
    for g in P:
        v = [i for i in range(N) if g >> i & 1]
        for a, b in itertools.combinations(v, 2):
            c[(a, b)] = c.get((a, b), 0) + 1
    return max(c.values())

rng = random.Random(15603)
bad = 0; cnt = 0
for N in (6, 7, 8, 9, 10):
    T = triples(N)
    for dens in (0.05, 0.15, 0.3, 0.6):
        for _ in range(6):
            P = set(m for m in T if rng.random() < dens)
            if not P:
                continue
            nu = nu_ind(sorted(P))
            L = list(P)
            for _ in range(10):
                rng.shuffle(L)
                M, used = [], 0
                for e in L:
                    if not e & used:
                        M.append(e); used |= e
                m = len(M)
                X2, X3 = stats(P, set(M))
                lb = max(r / 1000 * m - (r / 1000) ** 2 * X2 - (r / 1000) ** 3 * X3 for r in range(1001))
                lb2 = 5 / 18 * math.sqrt(m / codeg(P, N)) - 1 / 3
                cnt += 1
                if nu + 1e-9 < lb or nu + 1e-9 < lb2:
                    bad += 1; print('FAIL', N, dens, nu, lb, lb2)
print('checked', cnt, 'matchings; failures', bad)
