# Round 807: exact F_2 decision of Q(T_Z) >= d - 1 for general d via R186 (linear in (c, X) for fixed (b, u)).
# b-vectors in F_2^r (r = d - 1), canonical under row permutations; u in F_2^d \ 0; for each, solve the linear system
# over F_2, then decide whether det[diag(M_g); u] restricted to the solution space is a nonzero FUNCTION: expand it as a
# polynomial in the free coordinates, reduce exponents (x^2 = x) and test the multilinear reduction for zero.
import sys, itertools, time, numpy as np, sympy as sp
H = eval(sys.argv[1]); part, nparts = int(sys.argv[2]), int(sys.argv[3]); start = int(sys.argv[4]) if len(sys.argv) > 4 else 0
p = 2; groups = sorted(set(x[0] for x in H)); d = len(groups); r = d - 1
bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
def nullspace(A):
    A = A.copy() % p; m, n = A.shape; piv = []; row = 0
    for col in range(n):
        if row >= m: break
        nz = np.nonzero(A[row:, col])[0]
        if len(nz) == 0: continue
        k = row + nz[0]; A[[row, k]] = A[[k, row]]
        for rr in range(m):
            if rr != row and A[rr, col]: A[rr] = (A[rr] + A[row]) % p
        piv.append(col); row += 1
    free = [c for c in range(n) if c not in piv]
    N = np.zeros((n, len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        N[f, k] = 1
        for rr, pc in enumerate(piv): N[pc, k] = A[rr, f] % p
    return N
offs = [(i, j) for i in range(r) for j in range(r) if i != j]
cidx = {(w, j): k for k, (w, j) in enumerate(itertools.product(cv, range(r)))}
xidx = {ij: len(cidx) + k for k, ij in enumerate(offs)}; nvar = len(cidx) + len(offs)
vecs = list(itertools.product(range(2), repeat=r)); vid = {v: k for k, v in enumerate(vecs)}
perms = list(itertools.permutations(range(r)))
T = np.array([[vid[tuple(v[P[i]] for i in range(r))] for v in vecs] for P in perms], dtype=np.int64)
nv = len(vecs); allt = np.array(list(itertools.product(range(nv), repeat=len(bv))), dtype=np.int64)
code = lambda a: sum(a[:, k] * nv ** (len(bv) - 1 - k) for k in range(len(bv)))
self_ = code(allt); mn = self_.copy()
for P in range(len(perms)): mn = np.minimum(mn, code(T[P][allt]))
reps = allt[mn == self_][part::nparts]
us = [u for u in itertools.product(range(2), repeat=d) if any(u)]
print('d', d, 'b reps (this part)', len(reps), 'u', len(us), flush=True)
found = 0; t0 = time.time(); nsol = 0
for n_, tup in enumerate(reps):
    if n_ < start: continue
    b = {v: np.array(vecs[tup[k]]) for k, v in enumerate(bv)}
    if not any(any(b[v]) for v in bv): continue
    for u in us:
        ug = dict(zip(groups, u))
        A = np.zeros((d * len(offs), nvar), dtype=np.int64); row = 0
        for g in groups:
            for (i, j) in offs:
                for x in H:
                    if x[0] == g: A[row, cidx[(x[2], j)]] += b[x[1]][i]
                A[row, xidx[(i, j)]] += ug[g]; row += 1
        N = nullspace(A); dim = N.shape[1]
        if dim == 0: continue
        nsol += 1
        t = sp.symbols('t0:%d' % dim)
        sol = [sum(t[l] for l in range(dim) if N[k, l]) for k in range(nvar)]
        D = sp.Matrix([[sum(sol[cidx[(x[2], i)]] for x in H if x[0] == g and b[x[1]][i]) for g in groups] for i in range(r)] + [[ug[g] for g in groups]])
        P_ = sp.Poly(sp.expand(D.det()), *t, modulus=2)
        red = {}
        for mon, c in P_.terms():
            key = tuple(min(e, 1) for e in mon); red[key] = (red.get(key, 0) + int(c)) % 2
        if any(v for v in red.values()):
            found += 1; print('FOUND Q>=%d over F_2: b=%s u=%s' % (r, {v: b[v].tolist() for v in bv}, u), flush=True)
            if found >= 3: sys.exit(0)
    if n_ % 200 == 0: print('progress', n_, '/', len(reps), 'nonempty', nsol, 'found', found, round(time.time() - t0), flush=True)
print('DONE d', d, 'reps', len(reps), 'nonempty', nsol, 'found', found, round(time.time() - t0), flush=True)
