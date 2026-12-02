# Round 699: Lemma K for a fixed (B, C). Psi: F^d -> Mat_r, Psi(x) = sum_p x_p M_p, M_p = B T_p C^T.
# Valid A's (with B, C fixed) have rows u_i in Psi^{-1}(E_ii) = u_i^0 + ker Psi. A zero column p is reachable iff
# column p of A is zero or some k in ker Psi has k_p != 0.  Check on optimal F2 restrictions with r = Q < d.
import sys, random, time, itertools
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
def rank2(M):
    M = [list(map(int, row)) for row in M]; n = len(M); m = len(M[0]) if M else 0; r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c]: M[i] = [(a + b) % 2 for a, b in zip(M[i], M[r])]
        r += 1
    return r
def kernel_coords(vecs):
    # vecs: list of d vectors (flattened M_p); return set of p such that some kernel element of x -> sum x_p vecs_p has x_p != 0
    d = len(vecs); full = rank2(vecs); out = set()
    for p in range(d):
        others = [vecs[q] for q in range(d) if q != p]
        if rank2(others) == full if others else full == 0: out.add(p)  # p is not essential: dropping it keeps rank -> kernel element with x_p != 0
    return out
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(9, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    r = R.nuind(H)
    if r >= dims[0] or r < 1: continue
    out = model(dims, H, r)
    if out is None: continue
    A, B, C = out; d = dims[0]
    Ms = []
    for p in range(d):
        M = np.zeros((r, r), dtype=int)
        for x in H:
            if x[0] == p: M = (M + np.outer(B[:, x[1]], C[:, x[2]])) % 2
        Ms.append(M.flatten())
    zero_col = any(not A[:, p].any() for p in range(d))
    kc = kernel_coords(Ms)
    span_rank = rank2(Ms)
    st[('zero column already', zero_col)] += 1
    st[('reachable with fixed B,C', zero_col or bool(kc))] += 1
    st[('dim span M_p minus r', span_rank - r)] += 1
print('STATS', dict(sorted(st.items(), key=str)))
