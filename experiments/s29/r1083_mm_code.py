# Round 1083: code-type lower bound for R(<3,3,3>) over F_2.
# For T = <3,3,3> with A = M_3(F_2): the A-slice at X is the map Y -> XY, of rank 3 rank(X). In a decomposition of
# length r, X -> (a_l(X))_l satisfies weight >= 3 rank(X) for every X != 0 (rank of slice <= support size).
# Least r such that a multiset of r nonzero linear functionals on F_2^9 meets these weights: integer program.
import numpy as np, time, itertools
from scipy.optimize import milp, LinearConstraint, Bounds
def rank2(M):  # rank over F_2 of 3x3 matrix given as 9-bit int (row-major)
    rows = [(M >> (3*i)) & 7 for i in range(3)]; r = 0
    for bit in [4, 2, 1]:
        piv = next((i for i in range(r, 3) if rows[i] & bit), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(3):
            if i != r and rows[i] & bit: rows[i] ^= rows[r]
        r += 1
    return r
Xs = list(range(1, 512)); cols = list(range(1, 512))
A = np.array([[bin(X & c).count("1") % 2 for c in cols] for X in Xs], dtype=float)
lb = np.array([3*rank2(X) for X in Xs], dtype=float)
from collections import Counter
print("rank distribution of nonzero X:", Counter(rank2(X) for X in Xs))
t = time.time()
res = milp(c=np.ones(len(cols)), constraints=LinearConstraint(A, lb=lb, ub=np.inf), integrality=np.ones(len(cols)),
           bounds=Bounds(0, 9), options={"time_limit": 500})
print(f"code bound: r >= {res.fun if res.x is None else round(res.fun)} status {res.status} dual {getattr(res,'mip_dual_bound',None)} time {time.time()-t:.1f}s")
# LP relaxation value for reference
lp = milp(c=np.ones(len(cols)), constraints=LinearConstraint(A, lb=lb, ub=np.inf), bounds=Bounds(0, 9))
print(f"LP relaxation: {lp.fun:.4f}")
