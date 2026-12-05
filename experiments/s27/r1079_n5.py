# Round 1079: is there a binary [13,5,6] code? If yes, a rank-13 decomposition of F_32 multiplication could have
# A-, B-, C-codes without weight-5 words, and the tight-support lemma (weight exactly n) says nothing at r = 13.
import numpy as np, time
from scipy.optimize import milp, LinearConstraint, Bounds
def N2(k, d, tl=300):
    cols = list(range(1, 2**k))
    A = np.array([[bin(m & c).count("1") % 2 for c in cols] for m in range(1, 2**k)], dtype=float)
    return milp(c=np.ones(len(cols)), constraints=LinearConstraint(A, lb=d, ub=np.inf),
                integrality=np.ones(len(cols)), bounds=Bounds(0, d), options={"time_limit": tl})
for (k, d) in [(5, 6), (6, 7)]:
    t = time.time(); r = N2(k, d)
    print(f"N_2({k},{d}) = {round(r.fun) if r.x is not None else None} (status {r.status}, dual {getattr(r,'mip_dual_bound',None)}) {time.time()-t:.1f}s", flush=True)
    if r.x is not None and k == 5:
        cols = [c for c, m in zip(range(1, 32), np.round(r.x).astype(int)) for _ in range(m)]
        ws = sorted(set(sum(bin(m & c).count("1") % 2 for c in cols) for m in range(1, 32)))
        print("  columns", cols, "weights", ws)
