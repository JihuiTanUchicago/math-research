# Round 1085: for a decomposition of <3,3,3> over F_2 of length r, the A-code satisfies wt(X) >= 3 rank(X).
# Minimise the number of rank-one X with weight exactly 3 (binary e_X: wt(X) >= 4 - e_X), with sum of multiplicities = r.
import numpy as np, time
from scipy.optimize import milp, LinearConstraint, Bounds
def rank2(M):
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
R1 = [X for X in Xs if rank2(X) == 1]
W = np.array([[bin(X & c).count("1") % 2 for c in cols] for X in Xs], dtype=float)
nc, ne = len(cols), len(R1)
for r in []:
    rows, lbs = [], []
    for i, X in enumerate(Xs):
        row = np.zeros(nc + ne); row[:nc] = W[i]
        if rank2(X) == 1:
            row[nc + R1.index(X)] = 1.0; lbs.append(4.0)   # wt + e >= 4
        else:
            lbs.append(3.0*rank2(X))
        rows.append(row)
    tot = np.zeros(nc + ne); tot[:nc] = 1
    A = np.vstack(rows + [tot]); lb = np.array(lbs + [r]); ub = np.array([np.inf]*len(lbs) + [r])
    c = np.zeros(nc + ne); c[nc:] = 1
    integ = np.ones(nc + ne)
    bnds = Bounds(np.zeros(nc + ne), np.concatenate([np.full(nc, 9), np.ones(ne)]))
    t = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lb=lb, ub=ub), integrality=integ, bounds=bnds, options={"time_limit": 150})
    val = None if res.x is None else round(res.fun)
    print(f"r={r}: min #rank-one X with weight exactly 3 = {val} (status {res.status}, dual {getattr(res,'mip_dual_bound',None)}, {time.time()-t:.0f}s)", flush=True)
# LP relaxation (continuous x and e) as a quick lower bound
for r in [19, 20, 22]:
    rows, lbs = [], []
    for i, X in enumerate(Xs):
        row = np.zeros(nc + ne); row[:nc] = W[i]
        if rank2(X) == 1: row[nc + R1.index(X)] = 1.0; lbs.append(4.0)
        else: lbs.append(3.0*rank2(X))
        rows.append(row)
    tot = np.zeros(nc + ne); tot[:nc] = 1
    A = np.vstack(rows + [tot]); lb = np.array(lbs + [r]); ub = np.array([np.inf]*len(lbs) + [r])
    c = np.zeros(nc + ne); c[nc:] = 1
    res = milp(c=c, constraints=LinearConstraint(A, lb=lb, ub=ub), bounds=Bounds(np.zeros(nc+ne), np.concatenate([np.full(nc, 9), np.ones(ne)])))
    print(f"LP r={r}: lower bound on #rank-one X of weight 3 = {res.fun:.4f}", flush=True)
