# Round 1109: exact threshold degree of K-Clique on N vertices for small N by linear programming.
# thrdeg <= d iff there is a multilinear polynomial p of degree <= d (in +-1 variables) with f(x) p(x) >= 1 for all x
# (f in {-1,+1}); solved as an LP feasibility problem with scipy (HiGHS). Symmetry is not used (N <= 6).
import itertools, sys, time
import numpy as np
from scipy.optimize import linprog
def clique_vals(N, K):
    E = list(itertools.combinations(range(N), 2)); idx = {e: i for i, e in enumerate(E)}
    cl = [[idx[e] for e in itertools.combinations(S, 2)] for S in itertools.combinations(range(N), K)]
    X = np.array(list(itertools.product((0, 1), repeat=len(E))), dtype=np.int8)
    f = np.array([1 if any(all(x[i] for i in c) for c in cl) else -1 for x in X])
    return E, X, f
def feasible(X, f, d):
    m = X.shape[1]; S = 1 - 2 * X.astype(np.int8)  # +-1 encoding
    mons = [c for r in range(d + 1) for c in itertools.combinations(range(m), r)]
    A = np.ones((X.shape[0], len(mons)), dtype=np.float64)
    for j, c in enumerate(mons):
        for i in c: A[:, j] *= S[:, i]
    A_ub = -(f[:, None] * A); b_ub = -np.ones(X.shape[0])
    res = linprog(np.zeros(len(mons)), A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * len(mons), method='highs')
    return res.status == 0, len(mons)
out = []
for N, K in [(4, 3), (5, 3), (5, 4), (6, 3), (6, 4), (6, 5)]:
    t0 = time.time(); E, X, f = clique_vals(N, K); d = 0
    while True:
        ok, nm = feasible(X, f, d)
        if ok: break
        d += 1
    out.append(f"N={N} K={K}: thrdeg = {d} (lower bound min(K-1, N-K+1) = {min(K-1, N//2)}, upper C(K,2) = {K*(K-1)//2}), monomials at d: {nm}, {time.time()-t0:.1f}s")
    print(out[-1], flush=True)
open('r1109_out.txt', 'w').write("\n".join(out) + "\n")
