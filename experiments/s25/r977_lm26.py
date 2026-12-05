# Round 977: real (H_F) test on the 26-cell conflict gadget (x x x)(-x -x -x) (t = 12, nu_ind = 11):
# Levenberg-Marquardt for (A x B x C) T = <q> over R, q = 11 (control, must succeed) and q = 12 (the (H_R) question).
import sys, time, numpy as np
from scipy.optimize import least_squares
sys.argv = ['x', 'x0 x0 x0 ; -x0 -x0 -x0', '1']
src = open('r947_branch.py').read().split("if __name__=='__main__':")[0]
exec(src)
CL = parse(sys.argv[1]); nv = 1; cells = build(nv, len(CL)); H, dims = relabel(cells)
print('cells', len(H), 'dims', dims, flush=True)
def run(q, starts, seed, tmax):
    rng = np.random.default_rng(seed); n1, n2, n3 = dims
    I = np.array([c[0] for c in H]); J = np.array([c[1] for c in H]); K = np.array([c[2] for c in H])
    target = np.zeros((q, q, q)); target[np.arange(q), np.arange(q), np.arange(q)] = 1; target = target.ravel()
    def f(z):
        A = z[:q*n1].reshape(q, n1); B = z[q*n1:q*(n1+n2)].reshape(q, n2); C = z[q*(n1+n2):].reshape(q, n3)
        S = np.einsum('ie,je,ke->ijk', A[:, I], B[:, J], C[:, K])
        return S.ravel() - target
    best = 1e9; T0 = time.time(); s = 0
    while time.time() - T0 < tmax and s < starts:
        z0 = rng.normal(size=q*(n1+n2+n3)) * 0.7
        r = least_squares(f, z0, method='trf', max_nfev=400, xtol=1e-13, ftol=1e-13)
        best = min(best, np.linalg.norm(r.fun)); s += 1
        if best < 1e-8: break
    return best, s, time.time() - T0
for q, tmax in ((11, 120), (12, 300)):
    b, s, t = run(q, 200, q, tmax)
    print(f'q={q}: best residual {b:.3e} after {s} starts ({t:.0f}s)', flush=True)
