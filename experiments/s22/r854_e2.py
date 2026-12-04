# Round 854: sub-claim E2 of the K1 exchange route: if some codimension-one restriction has supp u = {g, h}, then
# Z - G_g or Z - G_h has a perfect induced matching (is full). Collect all 2-supports realised and test.
# Round 851: for random tight connected d = 4 two-cell-group supports without a PIM (so Q <= 3 by Lemma F), decide
# Q >= 3 over F_p via R186 (as r799_ff.py) and record the minimum |supp u| among codimension-one restrictions found.
# Usage: python3 r851_supp.py p seed T
import sys, random, time, itertools, numpy as np
from collections import Counter
from r666_lin import tight_lp
p = int(sys.argv[1]); seed = int(sys.argv[2]); T = float(sys.argv[3])
src = open('r725_local.py').read().split('st = Counter()')[0]
src = src.replace("d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d", "d = 4; rng = random.Random(seed); n = 8")
exec(src.split('from r725_red import reduced_model')[1])
r = 3
inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
def nullspace(A):
    A = A.copy() % p; m, n_ = A.shape; piv = []; row = 0
    for col in range(n_):
        if row >= m: break
        nz = np.nonzero(A[row:, col])[0]
        if len(nz) == 0: continue
        k = row + nz[0]; A[[row, k]] = A[[k, row]]
        A[row] = (A[row] * inv[A[row, col]]) % p
        for rr in range(m):
            if rr != row and A[rr, col]: A[rr] = (A[rr] - A[rr, col] * A[row]) % p
        piv.append(col); row += 1
    free = [c for c in range(n_) if c not in piv]
    N = np.zeros((n_, len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        N[f, k] = 1
        for rr, pc in enumerate(piv): N[pc, k] = (-A[rr, f]) % p
    return N
def d3(m):
    return (m[:, 0, 0] * (m[:, 1, 1] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 1]) - m[:, 0, 1] * (m[:, 1, 0] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 0]) + m[:, 0, 2] * (m[:, 1, 0] * m[:, 2, 1] - m[:, 1, 1] * m[:, 2, 0]))
def det4(a):
    tot = 0
    for c in range(4):
        minor = np.delete(np.delete(a, 0, axis=1), c, axis=2)
        tot = tot + ((-1) ** c) * a[:, 0, c] * d3(minor)
    return tot % p
vecs = list(itertools.product(range(p), repeat=r)); units = list(itertools.product(range(1, p), repeat=r)); perms = list(itertools.permutations(range(r)))
repcache = {}
def breps(nb):
    if nb in repcache: return repcache[nb]
    seen = set(); reps = []
    for Bt in itertools.product(range(len(vecs)), repeat=nb):
        B = np.array([vecs[t] for t in Bt]).T
        key = None
        for P in perms:
            BP = B[list(P), :]
            for s in units:
                k = tuple(((BP * np.array(s)[:, None]) % p).flatten())
                if key is None or k < key: key = k
        if key in seen: continue
        seen.add(key); reps.append(np.array(key).reshape(r, nb))
    repcache[nb] = reps; return reps
def supps(H):
    groups = sorted(set(x[0] for x in H)); bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
    cidx = {(w, j): k for k, (w, j) in enumerate(itertools.product(cv, range(r)))}
    offs = [(i, j) for i in range(r) for j in range(r) if i != j]
    xidx = {ij: len(cidx) + k for k, ij in enumerate(offs)}; nvar = len(cidx) + len(offs)
    us = [u for u in itertools.product(range(p), repeat=len(groups)) if sum(1 for a in u if a) == 2 and u[next(i for i in range(len(u)) if u[i])] == 1]
    reps = breps(len(bv)); found = set()
    for u in us:
        key = frozenset(g for g, a in zip(groups, u) if a)
        if key in found: continue
        ug = dict(zip(groups, u))
        for B in reps:
            b = {v: B[:, k] for k, v in enumerate(bv)}
            A = np.zeros((len(groups) * len(offs), nvar), dtype=np.int64); row = 0
            for g in groups:
                for (i, j) in offs:
                    for x in H:
                        if x[0] == g: A[row, cidx[(x[2], j)]] += b[x[1]][i]
                    A[row, xidx[(i, j)]] -= ug[g]; row += 1
            N = nullspace(A); dim = N.shape[1]
            if dim == 0 or p ** dim > 2000000: continue
            idx = np.arange(p ** dim, dtype=np.int64)
            coeffs = np.stack([(idx // p ** k) % p for k in range(dim)], axis=1)
            sol = (coeffs @ N.T) % p
            Mx = np.zeros((sol.shape[0], 4, 4), dtype=np.int64)
            for gi, g in enumerate(groups):
                for i in range(r):
                    Mx[:, i, gi] = sum(b[x[1]][i] * sol[:, cidx[(x[2], i)]] for x in H if x[0] == g)
                Mx[:, 3, gi] = ug[g]
            dets = det4(Mx % p)
            # keep only genuine |supp u| = 2 restrictions with X != 0
            ok = dets != 0
            if np.any(ok):
                Xs = sol[:, [xidx[o] for o in offs]]
                if np.any(ok & np.any(Xs != 0, axis=1)): found.add(key); break
    return found
def pim_without(H, h):
    rest = [x for x in H if x[0] != h]; gs = sorted(set(x[0] for x in rest))
    G = [[x for x in rest if x[0] == g] for g in gs]
    for pick in itertools.product(*G):
        if len({x[1] for x in pick}) < 3 or len({x[2] for x in pick}) < 3: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in rest): continue
        return True
    return False
def has_pim(H):
    G = [[x for x in H if x[0] == g] for g in range(4)]
    for pick in itertools.product(*G):
        if len({x[1] for x in pick}) < 4 or len({x[2] for x in pick}) < 4: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
        return True
    return False
def nu_ind3(H):
    for gs in itertools.combinations(range(4), 3):
        G = [[x for x in H if x[0] == g] for g in gs]
        for pick in itertools.product(*G):
            if len({x[1] for x in pick}) < 3 or len({x[2] for x in pick}) < 3: continue
            Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick); A_ = set(gs)
            if any(x not in P and x[0] in A_ and x[1] in Bs and x[2] in Cs for x in H): continue
            return True
    return False
st = Counter(); seen = set(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.8), rand_matching(0.8)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H) or has_pim(H): continue
    seen.add(key)
    if len(set(x[1] for x in H)) > 6: st['skip nb>6'] += 1; continue
    for key in supps(H):
        g, h = sorted(key)
        st[('E2: supp u = {g,h} realised; Z-G_g or Z-G_h has PIM', pim_without(H, g) or pim_without(H, h))] += 1
        if not (pim_without(H, g) or pim_without(H, h)): print('E2 FAIL', H, key, flush=True)
    st['supports'] += 1
print('p', p, 'supports', len(seen), round(time.time() - t0)); [print(v, k) for k, v in sorted(st.items(), key=str)]
