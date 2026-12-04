# Round 814: test whether supports reduce to known cases by "essential deletions".
# Deletion inequality (any field): removing all cells with one value v of one leg removes one slice, and
# Q(T) <= Q(T - v) + 1. If nu_ind(T - v) = nu_ind(T) - 1 and C642 holds for T - v, then C642 holds for T.
# Base cases: nu_ind <= 1 (R135), nu_ind = min number of values of a leg (flattening bound).
# ESS(T): exists a chain of essential deletions down to a base case. Tested on R136 gadget instances.
import sys, random, itertools, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from r644_sat import build, support
sys.setrecursionlimit(10000)
def nu_ind(cells):
    cells = list(cells); n = len(cells)
    if n == 0: return 0
    byval = {}
    for i, c in enumerate(cells):
        for f in range(3): byval.setdefault((f, c[f]), []).append(i)
    A = []; hi = []
    for (f, v), L in byval.items():
        if len(L) == 2: r = np.zeros(n); r[L] = 1; A.append(r); hi.append(1)
        assert len(L) <= 2
    for i, c in enumerate(cells):
        nb = [next((j for j in byval[(f, c[f])] if j != i), None) for f in range(3)]
        if all(x is not None for x in nb) and len(set(nb)) == 3:
            r = np.zeros(n); r[nb] = 1; A.append(r); hi.append(2)
    if not A: return n
    res = milp(c=-np.ones(n), constraints=LinearConstraint(np.array(A), -np.inf, hi), integrality=np.ones(n), bounds=Bounds(0, 1))
    return round(-res.fun)
memo = {}; calls = [0]
def ess(cells, nu=None):
    key = frozenset(cells)
    if key in memo: return memo[key]
    calls[0] += 1
    if nu is None: nu = nu_ind(cells)
    if nu <= 1 or nu == min(len({c[f] for c in cells}) for f in range(3)):
        memo[key] = (True, []); return memo[key]
    vals = sorted({(f, c[f]) for c in cells for f in range(3)}, key=str)
    for (f, v) in vals:
        sub = [c for c in cells if c[f] != v]
        if nu_ind(sub) == nu - 1:
            ok, chain = ess(sub, nu - 1)
            if ok: memo[key] = (True, [(f, v)] + chain); return memo[key]
    memo[key] = (False, []); return memo[key]
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 814)
    insts = [(3, [(1, 2, 3)])]
    for t in range(int(sys.argv[2]) if len(sys.argv) > 2 else 10):
        nvar = rng.randint(3, 4); m = rng.randint(2, 5)
        insts.append((nvar, [tuple((v + 1) * rng.choice([1, -1]) for v in rng.sample(range(nvar), 3)) for _ in range(m)]))
    for nvar, cl in insts:
        V, E = build(nvar, cl); cells = support(V, E); memo.clear(); calls[0] = 0; t0 = time.time()
        nu = nu_ind(cells); ok, chain = ess(cells, nu)
        print('nvar', nvar, 'clauses', len(cl), 'cells', len(cells), 'nu_ind', nu, 'ESS', ok, 'chain_len', len(chain), 'calls', calls[0], round(time.time() - t0, 1), flush=True)
