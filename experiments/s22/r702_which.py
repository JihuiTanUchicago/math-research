# Round 702b: in codimension-one hard cases (as r702_cod1.py), which a-groups p can be deleted (Q(Z - G_p) >= r, SAT)?
# Compare with supp kappa and group sizes.
import sys, random, time
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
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
    gs = Counter(x[0] for x in H)
    good = [p for p in range(d) if R.Qge([x for x in H if x[0] != p], r)]
    gin = [p for p in good if kappa[p]]; gout = [p for p in good if not kappa[p]]
    st[('some good p', bool(good))] += 1
    st[('good in supp kappa', bool(gin), 'good outside', bool(gout))] += 1
    st[('some good p in supp kappa with group size 1', any(gs[p] == 1 for p in gin), 'exists such p', any(kappa[p] and gs[p] == 1 for p in range(d)))] += 1
    st[('every singleton group good', all(p in good for p in range(d) if gs[p] == 1), 'has singleton', any(gs[p] == 1 for p in range(d)))] += 1
    if sum(st.values()) % 200 == 0: print("PARTIAL", dict(sorted(st.items(), key=str)), flush=True)
print('STATS', dict(sorted(st.items(), key=str)))
