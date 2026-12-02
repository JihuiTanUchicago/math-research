# Round 702: codimension-one hard cases of Lemma K (R150): first F2 restriction (A, B, C) to <r>, no zero A-column,
# M_p independent, dim ker A = 1 (d = r + 1). Then M_p = D_p + kappa_p L. Record rank L, nnz L, |supp kappa|,
# a-group sizes, and print a few smallest examples.
import sys, random, time
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); shown = 0
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(10, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    r = R.nuind(H); d = dims[0]
    if r < 1 or r != d - 1: continue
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
    kappa = [int(any(M[j, k] for j in range(r) for k in range(r) if j != k)) for M in Ms]
    L = next(M for M in Ms if any(M[j, k] for j in range(r) for k in range(r) if j != k)).copy()
    np.fill_diagonal(L, 0)
    same = all(((M - np.diag(np.diag(M))) % 2 == (L if kappa[p] else 0)).all() for p, M in enumerate(Ms))
    gs = Counter(x[0] for x in H)
    st[('offdiag = kappa_p L', same)] += 1
    st[('rank L', rank2(L), 'nnz L', int(L.sum()))] += 1
    st[('|supp kappa|', sum(kappa), 'kappa-groups of size 2', sum(1 for p in range(d) if kappa[p] and gs[p] == 2))] += 1
    st[('r', r)] += 1
    if shown < 3 and r <= 3:
        shown += 1; print('EX', H, 'r', r, '\nA', A.tolist(), '\nB', B.tolist(), '\nC', C.tolist(), '\nkappa', kappa, 'L', L.tolist(), flush=True)
print('STATS', dict(sorted(st.items(), key=str)))
