# Round 798: numerical search for real solutions of the R186 uniform system on a d = 4 support (dense pattern):
# unknowns b_v, c_w in R^3, u_1..u_3 (u_0 = 1), X = offdiag(M_0); equations offdiag(M_g) = u_g offdiag(M_0) (g = 1..3);
# report solutions with large R186 determinant relative to the scale (normalized), and min |coordinate|.
import sys, numpy as np
from scipy.optimize import least_squares
H = eval(sys.argv[1]); seed = int(sys.argv[2]); trials = int(sys.argv[3])
rng = np.random.default_rng(seed)
groups = sorted(set(x[0] for x in H)); bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H)); r = 3
nb, nc = len(bv), len(cv)
def unpack(z):
    B = {v: z[3 * k:3 * k + 3] for k, v in enumerate(bv)}
    C = {v: z[3 * nb + 3 * k:3 * nb + 3 * k + 3] for k, v in enumerate(cv)}
    u = np.concatenate([[1.0], z[3 * (nb + nc):3 * (nb + nc) + len(groups) - 1]])
    return B, C, u
def Ms(B, C):
    return {g: sum(np.outer(B[x[1]], C[x[2]]) for x in H if x[0] == g) for g in groups}
off = ~np.eye(3, dtype=bool)
def F(z):
    B, C, u = unpack(z); M = Ms(B, C)
    res = [ (M[g] - u[k] * M[groups[0]])[off] for k, g in enumerate(groups) if k > 0]
    # normalization: fix scale of each value vector
    res.append([np.linalg.norm(B[v]) - 1 for v in bv]); res.append([np.linalg.norm(C[v]) - 1 for v in cv])
    D = np.array([[M[g][i, i] for g in groups] for i in range(3)] + [list(u)])
    res.append([np.linalg.det(D) * z[-1] - 1])   # Rabinowitsch: det != 0
    return np.concatenate(res)
best = None
for t in range(trials):
    z0 = rng.normal(size=3 * (nb + nc) + len(groups))
    sol = least_squares(F, z0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
    B, C, u = unpack(sol.x); M = Ms(B, C)
    D = np.array([[M[g][i, i] for g in groups] for i in range(3)] + [list(u)])
    det = abs(np.linalg.det(D)); res = np.linalg.norm(F(sol.x))
    mincoord = min(min(abs(B[v]).min() for v in bv), min(abs(C[v]).min() for v in cv))
    minu = abs(u).min(); Xmin = abs(M[groups[0]][off]).min()
    if res < 1e-9:
        rec = (det, mincoord, minu, Xmin, res)
        if best is None or det * min(mincoord, minu) > best[0] * min(best[1], best[2]): best = rec
    if t % 20 == 0 or res < 1e-6: print('trial', t, 'res %.1e det %.3e mincoord %.3e min|u| %.3e min|X| %.3e' % (res, det, mincoord, minu, Xmin), flush=True)
print('BEST (det, min coord, min |u|, min |X|, residual):', best, flush=True)
