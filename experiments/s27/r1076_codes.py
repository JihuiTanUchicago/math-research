# Round 1076: exact N_2(k, d) (least length of a binary linear [N, k, >= d] code) for d = k, by integer programming.
# Variables x_c >= 0 integer for each nonzero column c in F_2^k; for each nonzero message m:
#   sum_{c : <m,c> = 1} x_c >= d.  Minimize sum x_c.  (Every linear code without zero columns is such a multiset;
#   injectivity holds because every nonzero message has weight >= d >= 1.)
import numpy as np, sys, time
from scipy.optimize import milp, LinearConstraint, Bounds
def N2(k, d, tl=400):
    cols = list(range(1, 2**k))
    A = np.array([[bin(m & c).count("1") % 2 for c in cols] for m in range(1, 2**k)], dtype=float)
    res = milp(c=np.ones(len(cols)), constraints=LinearConstraint(A, lb=d, ub=np.inf),
               integrality=np.ones(len(cols)), bounds=Bounds(0, d), options={"time_limit": tl})
    return res
def griesmer(k, d):
    return sum(-(-d // 2**i) for i in range(k))
for k in range(1, 9):
    t = time.time(); r = N2(k, k)
    status = "optimal" if r.status == 0 else f"status {r.status}"
    val = round(r.fun) if r.x is not None else None
    lb = getattr(r, "mip_dual_bound", None)
    print(f"k={k}: N_2(k,k) = {val} ({status}, dual bound {lb}), Griesmer {griesmer(k,k)}, time {time.time()-t:.1f}s", flush=True)
