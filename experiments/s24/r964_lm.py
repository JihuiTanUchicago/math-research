# Round 964: Levenberg-Marquardt (real) for <q> = sum_e x_u (x) x_v (x) c_e on graph tensors.
import sys, numpy as np, time
from scipy.optimize import least_squares
exec(open('r964_als.py').read().split("if __name__ == '__main__':")[0])
def lm(colours, edges, q, starts, seed):
    rng = np.random.default_rng(seed); terms = setup(colours, edges); V = sorted(colours); nE = len(edges)
    idx = {('x', w): i for i, w in enumerate(V)}; idx.update({('c', e): len(V) + e for e in range(nE)})
    target = unit(q).ravel(); best = 1e9
    def f(z):
        Z = z.reshape(-1, q); T = np.zeros((q, q, q))
        for t in terms:
            T += np.einsum('i,j,k->ijk', *[Z[idx[s]] for s in t])
        return T.ravel() - target
    for s in range(starts):
        z0 = rng.normal(size=(len(V) + nE) * q)
        r = least_squares(f, z0, method='trf', max_nfev=3000, xtol=1e-14, ftol=1e-14)
        best = min(best, np.linalg.norm(r.fun))
        if best < 1e-9: break
    return best, s + 1
if __name__ == '__main__':
    graphs = {
        'prism': ({0: 1, 1: 2, 2: 3, 3: 2, 4: 3, 5: 1}, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
        'triangle': ({0: 1, 1: 2, 2: 3}, [(0, 1), (1, 2), (0, 2)]),
        'C5': ({0: 1, 1: 2, 2: 1, 3: 2, 4: 3}, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    }
    name, q, starts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    t = time.time(); b, n = lm(*graphs[name], q, starts, 2)
    print(f'{name} q={q}: best residual {b:.2e} after {n} starts ({time.time()-t:.0f}s)', flush=True)
