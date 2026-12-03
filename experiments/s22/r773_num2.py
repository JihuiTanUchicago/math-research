# Round 773: numeric feasibility of dumped joint circuit systems (complex, nonzero variables as exp(w)).
import pickle, sys, numpy as np, itertools
from scipy.optimize import least_squares
for f in sys.argv[1:]:
    H, q, circ, pat, sdr, r = pickle.load(open(f, 'rb'))
    names = sorted(k for k, v in pat.items() if v)
    idx = {k: t for t, k in enumerate(names)}
    nN = len(circ); nv = len(names) + nN + (len(circ) - 1)
    qc = [x for x in H if x[0] == q]
    def vals(w):
        z = np.exp(w[:nv] + 1j * w[nv:])
        return z
    def entries(z):
        out = []; diag = []
        for t, p in enumerate(circ):
            Np = z[len(names) + t]
            cells = [(x, 1.0) for x in H if x[0] == p] + [(x, Np) for x in qc]
            for i in range(r):
                for j in range(r):
                    e = 0
                    for x, wgt in cells:
                        kb, kc = ('b', x[1], i), ('c', x[2], j)
                        if pat[kb] and pat[kc]: e += wgt * z[idx[kb]] * z[idx[kc]]
                    if i != j: out.append(e)
                    elif i == sdr[p]: diag.append(e)
        return np.array(out), np.array(diag)
    def F(w):
        z = vals(w); o, dg = entries(z)
        tg = np.concatenate([[1.0], z[len(names) + nN:]])
        e = np.concatenate([o, dg - tg])
        return np.concatenate([e.real, e.imag])
    best = None
    rng = np.random.default_rng(0)
    for trial in range(60):
        w0 = rng.normal(0, 1, 2 * nv)
        res = least_squares(F, w0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
        z = vals(res.x); o, dg = entries(z)
        tg = np.concatenate([[1.0], z[len(names) + nN:]])
        rr = max(np.abs(o).max() if len(o) else 0.0, np.abs(dg - tg).max())
        mind = np.abs(dg).min() if len(dg) else 1.0
        scale = np.abs(z).max() / np.abs(z).min()
        if best is None or rr < best[0]: best = (rr, mind, scale)
        if rr < 1e-10 and mind > 1e-6 and scale < 1e8: break
    print(f, 'circuit', circ, 'q', q, 'vars', nv, 'best residual', best[0], 'min |diag|', best[1], 'scale', best[2], flush=True)
