# Round 979: warm-start real LM for (H_R). Start from an exact restriction onto <q-1> given by an induced matching of
# size q-1 (selection rows), add one random row per factor, and run LM for <q>.
# Control: satisfiable gadget (x0 x0 x0) (t = 6 = nu_ind): start from 5 cells of a maximum induced matching.
# Test: unsatisfiable 26-cell gadget (x0 x0 x0 ; -x0 -x0 -x0) (t = 12, nu_ind = 11): start from 11 cells.
import sys, time, itertools, numpy as np
from scipy.optimize import least_squares
from pysat.formula import IDPool
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
sys.argv = ['x', 'x0 x0 x0', '1']
exec(open('r947_branch.py').read().split("if __name__=='__main__':")[0])
def max_ind_matching(H):
    N = {i: set() for i in range(len(H))}
    for i, j in itertools.combinations(range(len(H)), 2):
        if any(H[i][f] == H[j][f] for f in range(3)): N[i].add(j); N[j].add(i)
    best = None
    for k in range(1, len(H) + 1):
        pool = IDPool(); x = [pool.id(i) for i in range(len(H))]; cl = []
        for i in N:
            for j in N[i]:
                if i < j: cl.append([-x[i], -x[j]])
        # induced: no cell outside the set may meet the box in all three coordinates
        cl += CardEnc.atleast(lits=x, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses
        S = Glucose4(bootstrap_with=cl)
        found = None
        while S.solve():
            m = S.get_model(); sel = [i for i in range(len(H)) if m[i] > 0]
            box = [set(H[i][f] for i in sel) for f in range(3)]
            extra = [c for c in range(len(H)) if c not in sel and all(H[c][f] in box[f] for f in range(3))]
            if not extra: found = sel; break
            S.add_clause([-x[i] for i in sel])
        S.delete()
        if found is None: return best
        best = found
    return best
def run(formula, starts, tmax, seed):
    global CL
    CL = parse(formula); cells = build(1, len(CL)); H, dims = relabel(cells)
    M = max_ind_matching(H); q = len(M) + (1 if formula.count(';') else 0)
    if not formula.count(';'): M = M[:-1]; q = len(M) + 1
    n1, n2, n3 = dims; I = np.array([c[0] for c in H]); J = np.array([c[1] for c in H]); K = np.array([c[2] for c in H])
    target = np.zeros((q, q, q)); target[np.arange(q), np.arange(q), np.arange(q)] = 1; target = target.ravel()
    def f(z):
        A = z[:q*n1].reshape(q, n1); B = z[q*n1:q*(n1+n2)].reshape(q, n2); C = z[q*(n1+n2):].reshape(q, n3)
        return np.einsum('ie,je,ke->ijk', A[:, I], B[:, J], C[:, K]).ravel() - target
    rng = np.random.default_rng(seed); best = 1e9; T0 = time.time(); s = 0
    while time.time() - T0 < tmax and s < starts:
        A = np.zeros((q, n1)); B = np.zeros((q, n2)); C = np.zeros((q, n3))
        for r, c in enumerate(M): A[r, H[c][0]] = 1; B[r, H[c][1]] = 1; C[r, H[c][2]] = 1
        A[q-1] = rng.normal(size=n1); B[q-1] = rng.normal(size=n2); C[q-1] = rng.normal(size=n3)
        z0 = np.concatenate([A.ravel(), B.ravel(), C.ravel()]) + 0.05 * rng.normal(size=q*(n1+n2+n3))
        r = least_squares(f, z0, method='trf', max_nfev=300, xtol=1e-13, ftol=1e-13)
        best = min(best, np.linalg.norm(r.fun)); s += 1
        if best < 1e-8: break
    print(f'{formula}: cells {len(H)} dims {dims} start matching {len(M)} target q={q}: best residual {best:.3e} after {s} starts ({time.time()-T0:.0f}s)', flush=True)
run('x0 x0 x0', 40, 120, 1)
run('x0 x0 x0 ; -x0 -x0 -x0', 40, 330, 2)
