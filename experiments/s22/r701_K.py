# Round 701: structure of Lemma K. For a restriction (A, B, C) of T_Z to <r> with r < d and no zero A-column:
# M_p = B T_p C^T; Psi(x) = sum_p x_p M_p. Kernel trick: any kappa != 0 with Psi(kappa) = 0 gives A + u kappa^T,
# still a restriction, with column p zeroed (kappa_p != 0). Off-diagonal patterns v_jk = (M_p[j,k])_p lie in ker A.
# Record: dim ker Psi, dim ker A, rank of off-diagonal patterns, whether all M_p diagonal.
import sys, random, time
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
def rank2(M):
    M = [list(map(int, row)) for row in np.array(M) % 2]; rk = 0
    if not M: return 0
    ncol = len(M[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c]: M[i] = [(x + y) % 2 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(10, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    r = R.nuind(H)
    if r < 1 or r >= dims[0]: continue
    out = model(dims, H, r)
    if out is None: continue
    A, B, C = out; d = dims[0]
    if any(not A[:, p].any() for p in range(d)): st['zero column'] += 1; continue
    Ms = []
    for p in range(d):
        T = np.zeros((dims[1], dims[2]), dtype=int)
        for x in H:
            if x[0] == p: T[x[1], x[2]] = 1
        Ms.append((B @ T @ C.T) % 2)
    Psi = np.array([M.flatten() for M in Ms]).T  # r^2 x d
    kpsi = d - rank2(Psi); kA = d - rank2(A)
    off = [[Ms[p][j, k] for p in range(d)] for j in range(r) for k in range(r) if j != k]
    roff = rank2(off) if off else 0
    diag = all((M == np.diag(np.diag(M))).all() for M in Ms)
    st[('kerPsi>0', kpsi > 0)] += 1
    st[('diag', diag, 'kerPsi>0', kpsi > 0)] += 1
    st[('offrank == dim kerA', roff == kA)] += 1
    if kpsi == 0: st[('kerPsi=0: offrank, kerA', roff, kA)] += 1
print('STATS', dict(sorted(st.items(), key=str)))
