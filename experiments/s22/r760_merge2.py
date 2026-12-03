# Round 742: minimal absorption radius around supp kappa (groups graph), from r741_abs.py
# Round 741: absorption test for Lemma K in codimension one (d = r + 1, M_p independent, R151 normal form).
# Keep B, C fixed on all values except those used by cells of the groups in supp kappa (free columns), A free;
# require a zero A-column at some p. Variants: free values of supp-kappa groups (V1); free values of their cells and
# of the partners of those cells (V2).
import sys, random, time, itertools
from collections import Counter
import numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
def model_cols(dims, cells, r, B, C, fb, fc, zp):
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    for f, F, free in ((1, B, fb), (2, C, fc)):
        for v in range(dims[f]):
            if v in free: continue
            for i in range(r): cl.append([M[f][i][v]] if F[i, v] else [-M[f][i][v]])
    for i in range(r): cl.append([-M[0][i][zp]])
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    S = Cadical153(bootstrap_with=cl); ok = S.solve(); S.delete(); return ok
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(10, n * n)); Hs = set()
    while len(Hs) < m:
        a, b = rng.randrange(n), rng.randrange(n); Hs.add((a, b, 3 * n - a - b))
    H = list(Hs)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    r = R.nuind(H); d = dims[0]
    if r < 2 or r != d - 1 or r > 4: continue
    out = model(dims, H, r)
    if out is None: continue
    A, B, C = out
    if any(not A[:, p].any() for p in range(d)): continue
    Ms = []
    for p in range(d):
        T = np.zeros((dims[1], dims[2]), dtype=int)
        for x in H:
            if x[0] == p: T[x[1], x[2]] = 1
        Ms.append((B @ T @ C.T) % 2)
    if rank2([M.flatten() for M in Ms]) < d: continue

    # normalize: find q such that the other r columns of A are independent
    def rk(vs): return rank2([np.array(v) for v in vs])
    info = None
    for q in range(d):
        Rg = [p for p in range(d) if p != q]
        if rk([A[:, p] for p in Rg]) == r:
            # solve A_R^{-1} over F2 by brute force on N: A[:, q] = sum_k N_k A[:, Rg[k]]
            for N in itertools.product((0, 1), repeat=r):
                if np.array_equal(sum(N[k] * A[:, Rg[k]] for k in range(r)) % 2, A[:, q] % 2):
                    info = (q, Rg, N); break
        if info: break
    if info is None: st['no normalization'] += 1; continue
    q, Rg, N = info
    K = [k for k in range(r) if N[k]]
    rq = rank2([Ms[q][i] for i in range(r)])
    rkK = tuple(sorted(rank2([Ms[Rg[k]][i] for i in range(r)]) for k in K))
    if len(K) != 1: continue
    k = K[0]; pk = Rg[k]
    Hm = [((pk if x[0] == q else x[0]), x[1], x[2]) for x in H]
    gl = sorted({x[0] for x in Hm}); Hm = [(gl.index(x[0]), x[1], x[2]) for x in Hm]
    tm = tight_lp(Hm)
    # PIM of merged support (r groups) by brute force
    G = [[x for x in Hm if x[0] == g] for g in range(r)]
    pim = False
    for pick in itertools.product(*G):
        if len({x[1] for x in pick}) < r or len({x[2] for x in pick}) < r: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in Hm): continue
        pim = True; break
    st[('|K|=1', 'merged support tight', tm, 'merged support has PIM', pim)] += 1
    if tm and not pim and st['shown'] < 2: st['shown'] += 1; print('EX merged', sorted(Hm), 'r', r, 'original', sorted(H), flush=True)
print('STATS'); [print(v, k) for k, v in sorted(st.items(), key=lambda t: -t[1])]
