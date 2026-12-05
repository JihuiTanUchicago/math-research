# Round 964: numerical search (complex numbers) for <q> = sum_e x_u (x) x_v (x) c_e (graph-tensor restriction,
# factors by colours). Block coordinate descent: each block (one vertex vector, or all c_e) enters linearly.
# Reports the best residual over random starts; residual ~ 0 suggests Q >= q over C.
import sys, numpy as np, time
def unit(q):
    U = np.zeros((q, q, q)); 
    for i in range(q): U[i, i, i] = 1
    return U
def setup(colours, edges):
    terms = []
    for e, (u, v) in enumerate(edges):
        cu, cv = colours[u], colours[v]; h = 6 - cu - cv
        slot = {cu - 1: ('x', u), cv - 1: ('x', v), h - 1: ('c', e)}
        terms.append([slot[f] for f in range(3)])
    return terms
def build(terms, X, C, q):
    T = np.zeros((q, q, q), dtype=complex)
    for t in terms:
        vecs = [X[o] if k == 'x' else C[o] for k, o in t]
        T += np.einsum('i,j,k->ijk', *vecs)
    return T
def lin_block(terms, X, C, q, block):
    # residual is linear in the block variables: build design matrix by unit perturbations
    kind, obj = block
    base = build(terms, {**X, **({obj: np.zeros(q)} if kind == 'x' else {})}, ({**C, obj: np.zeros(q)} if kind == 'c' else C), q)
    cols = []
    for i in range(q):
        ei = np.zeros(q); ei[i] = 1
        Xi = {**X, obj: ei} if kind == 'x' else X; Ci = {**C, obj: ei} if kind == 'c' else C
        Xb = {**X, obj: np.zeros(q)} if kind == 'x' else X; Cb = {**C, obj: np.zeros(q)} if kind == 'c' else C
        cols.append((build(terms, Xi, Ci, q) - build(terms, Xb, Cb, q)).ravel())
    return base.ravel(), np.array(cols).T
def run(colours, edges, q, starts, iters, seed):
    rng = np.random.default_rng(seed); terms = setup(colours, edges); target = unit(q).ravel(); best = 1e9
    V = sorted(colours)
    for s in range(starts):
        X = {w: rng.normal(size=q) + 1j * rng.normal(size=q) for w in V}
        C = {e: rng.normal(size=q) + 1j * rng.normal(size=q) for e in range(len(edges))}
        blocks = [('c', e) for e in range(len(edges))] + [('x', w) for w in V]
        for it in range(iters):
            for b in blocks:
                base, M = lin_block(terms, X, C, q, b)
                sol, *_ = np.linalg.lstsq(M, target - base, rcond=None)
                if b[0] == 'x': X[b[1]] = sol
                else: C[b[1]] = sol
            res = np.linalg.norm(build(terms, X, C, q).ravel() - target)
            if res < 1e-10: break
        best = min(best, res)
    return best
if __name__ == '__main__':
    graphs = {
        'prism': ({0: 1, 1: 2, 2: 3, 3: 2, 4: 3, 5: 1}, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
        'triangle': ({0: 1, 1: 2, 2: 3}, [(0, 1), (1, 2), (0, 2)]),
        'C5': ({0: 1, 1: 2, 2: 1, 3: 2, 4: 3}, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    }
    name, q, starts, iters = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    t = time.time(); b = run(*graphs[name], q, starts, iters, 1)
    print(f'{name} q={q}: best residual over {starts} starts = {b:.2e} ({time.time()-t:.0f}s)', flush=True)
