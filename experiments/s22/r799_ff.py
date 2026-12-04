# Round 799: exact finite-field decision of Q(T_Z) >= d-1 (d = 4) via R186, linear in (c, X) for fixed (b, u).
# For every b-matrix (up to coordinate scaling and permutation) and every projective u, solve
#   sum_{cells (g,v,w)} b_v[i] c_w[j] - u_g X_ij = 0   (i != j, all g)
# over F_p for (c, X), enumerate the solution space and test det[diag(M_g)_g ; u] != 0.
import sys, itertools, time, numpy as np
p = int(sys.argv[1]); H = eval(sys.argv[2]); part, nparts = int(sys.argv[3]), int(sys.argv[4])
r = 3; groups = sorted(set(x[0] for x in H)); bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
def nullspace(A):
    A = A.copy() % p; m, n = A.shape; piv = []; row = 0
    for col in range(n):
        if row >= m: break
        nz = np.nonzero(A[row:, col])[0]
        if len(nz) == 0: continue
        k = row + nz[0]; A[[row, k]] = A[[k, row]]
        A[row] = (A[row] * inv[A[row, col]]) % p
        for rr in range(m):
            if rr != row and A[rr, col]: A[rr] = (A[rr] - A[rr, col] * A[row]) % p
        piv.append(col); row += 1
    free = [c for c in range(n) if c not in piv]
    N = np.zeros((n, len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        N[f, k] = 1
        for rr, pc in enumerate(piv): N[pc, k] = (-A[rr, f]) % p
    return N
cidx = {(w, j): k for k, (w, j) in enumerate(itertools.product(cv, range(r)))}
offs = [(i, j) for i in range(r) for j in range(r) if i != j]
xidx = {ij: len(cidx) + k for k, ij in enumerate(offs)}
nvar = len(cidx) + len(offs)
def det4(Mx):   # batch determinant mod p of shape (N, 4, 4) via integer cofactor expansion
    a = Mx
    def d3(m):
        return (m[:, 0, 0] * (m[:, 1, 1] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 1]) - m[:, 0, 1] * (m[:, 1, 0] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 0]) + m[:, 0, 2] * (m[:, 1, 0] * m[:, 2, 1] - m[:, 1, 1] * m[:, 2, 0]))
    tot = 0
    for c in range(4):
        minor = np.delete(np.delete(a, 0, axis=1), c, axis=2)
        tot = tot + ((-1) ** c) * a[:, 0, c] * d3(minor)
    return tot % p
# canonical b-matrices under coordinate scaling (diagonal S) and coordinate permutations
vecs = list(itertools.product(range(p), repeat=r))
units = list(itertools.product(range(1, p), repeat=r))
perms = list(itertools.permutations(range(r)))
seen = set(); reps = []
for Bt in itertools.product(range(len(vecs)), repeat=len(bv)):
    B = np.array([vecs[t] for t in Bt]).T   # r x nb
    key = None
    for P in perms:
        BP = B[list(P), :]
        for s in units:
            k = tuple(((BP * np.array(s)[:, None]) % p).flatten())
            if key is None or k < key: key = k
    if key in seen: continue
    seen.add(key); reps.append(np.array(key).reshape(r, len(bv)))
reps = reps[part::nparts]
us = [u for u in itertools.product(range(p), repeat=len(groups)) if any(u) and u[next(i for i in range(len(u)) if u[i])] == 1]
print('p', p, 'b reps (this part)', len(reps), 'u', len(us), flush=True)
found = 0; t0 = time.time(); maxdim = 0; skipped = 0
for n_, B in enumerate(reps):
    b = {v: B[:, k] for k, v in enumerate(bv)}
    for u in us:
        ug = dict(zip(groups, u))
        A = np.zeros((len(groups) * len(offs), nvar), dtype=np.int64); row = 0
        for g in groups:
            for (i, j) in offs:
                for x in H:
                    if x[0] == g: A[row, cidx[(x[2], j)]] += b[x[1]][i]
                A[row, xidx[(i, j)]] -= ug[g]; row += 1
        N = nullspace(A); dim = N.shape[1]; maxdim = max(maxdim, dim)
        if dim == 0: continue
        if p ** dim > 3000000: skipped += 1; print('SKIP dim', dim, flush=True); continue
        hit = None
        total = p ** dim; step = 200000
        for start in range(0, total, step):
            idx = np.arange(start, min(total, start + step), dtype=np.int64)
            coeffs = np.stack([(idx // p ** k) % p for k in range(dim)], axis=1)
            sol = (coeffs @ N.T) % p
            Mx = np.zeros((sol.shape[0], 4, 4), dtype=np.int64)
            for gi, g in enumerate(groups):
                for i in range(r):
                    Mx[:, i, gi] = sum(b[x[1]][i] * sol[:, cidx[(x[2], i)]] for x in H if x[0] == g)
                Mx[:, 3, gi] = ug[g]
            dets = det4(Mx % p)
            if np.any(dets != 0): hit = sol[int(np.nonzero(dets)[0][0])]; break
        if hit is not None:
            found += 1
            print('FOUND Q>=3 over F_%d: B=%s u=%s sol=%s' % (p, B.tolist(), u, hit.tolist()), flush=True)
            if found >= 3: sys.exit(0)
        continue
        Mx = np.zeros((sol.shape[0], 4, 4), dtype=np.int64)
        for gi, g in enumerate(groups):
            for i in range(r):
                Mx[:, i, gi] = sum(b[x[1]][i] * sol[:, cidx[(x[2], i)]] for x in H if x[0] == g)
            Mx[:, 3, gi] = ug[g]
        dets = det4(Mx % p)
        if np.any(dets != 0):
            found += 1; k = int(np.nonzero(dets)[0][0])
            print('FOUND Q>=3 over F_%d: B=%s u=%s sol=%s' % (p, B.tolist(), u, sol[k].tolist()), flush=True)
            if found >= 3: sys.exit(0)
    if n_ % 200 == 0: print('progress', n_, '/', len(reps), 'found', found, 'maxdim', maxdim, 'skipped', skipped, round(time.time() - t0), flush=True)
print('DONE p', p, 'reps', len(reps), 'found', found, 'maxdim', maxdim, 'skipped', skipped, round(time.time() - t0), flush=True)
