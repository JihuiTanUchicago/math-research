# Round 800: exact F_p decision of Q(T_Z) >= 3 (d = 4) via R186, for p >= 5, with symmetry reduction:
#  - column scalings of B by the subgroup Lambda of (F*)^4 induced by cell scalings (lambda_v mu_w = kappa_g),
#  - row scalings S and row permutations of B;
# each b_v is enumerated as 0 or a projective point; canonical projective 4-tuples under rows; then all column-scale
# cosets of (F*)^4 / Lambda. For fixed (B, u) the system is linear in (c, X); det[diag(M_g); u] restricted to the solution
# space is a polynomial of total degree <= 3 < p in the coordinates, so it has a nonzero F_p point iff it is a nonzero
# polynomial: decided exactly by sympy expansion.
import sys, itertools, time, numpy as np, sympy as sp
p = int(sys.argv[1]); H = eval(sys.argv[2]); part, nparts = int(sys.argv[3]), int(sys.argv[4]); start = int(sys.argv[5]) if len(sys.argv) > 5 else 0
assert p >= 5
r = 3; groups = sorted(set(x[0] for x in H)); bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
exec(open('r799_ff.py').read().split('# canonical b-matrices')[0].split('inv = [0]')[1].split('\n', 1)[1])
# multiplicative subgroup Lambda: lambda in (F*)^nb such that exist mu, kappa with lambda_v mu_w = kappa_g on all cells
Fs = list(range(1, p)); Lam = set()
for lam in itertools.product(Fs, repeat=len(bv)):
    L = dict(zip(bv, lam)); ok = False
    for kap in itertools.product(Fs, repeat=len(groups)):
        K = dict(zip(groups, kap)); mu = {}; good = True
        for g, v, w in H:
            m = K[g] * inv[L[v]] % p
            if mu.setdefault(w, m) != m: good = False; break
        if good: ok = True; break
    if ok: Lam.add(lam)
cosets = []; covered = set()
for s in itertools.product(Fs, repeat=len(bv)):
    if s in covered: continue
    cosets.append(s)
    for l in Lam: covered.add(tuple(a * b % p for a, b in zip(s, l)))
print('|Lambda|', len(Lam), 'cosets', len(cosets), flush=True)
P = [(0, 0, 0)] + [v for v in itertools.product(range(p), repeat=3) if any(v) and v[next(i for i in range(3) if v[i])] == 1]
Pidx = {v: k for k, v in enumerate(P)}
def proj(v):
    if not any(v): return (0, 0, 0)
    a = inv[v[next(i for i in range(3) if v[i])]]; return tuple(x * a % p for x in v)
G = [(perm, s) for perm in itertools.permutations(range(3)) for s in itertools.product(Fs, repeat=3)]
T = np.array([[Pidx[proj(tuple(P[k][perm[i]] * s[i] % p for i in range(3)))] for k in range(len(P))] for perm, s in G], dtype=np.int64)
n = len(P); allt = np.array(list(itertools.product(range(n), repeat=len(bv))), dtype=np.int64)
codes = None
for gi in range(len(G)):
    img = T[gi][allt]; c = sum(img[:, k] * n ** (len(bv) - 1 - k) for k in range(len(bv)))
    codes = c if codes is None else np.minimum(codes, c)
selfcode = sum(allt[:, k] * n ** (len(bv) - 1 - k) for k in range(len(bv)))
reps = allt[codes == selfcode]
reps = reps[part::nparts]
us = [u for u in itertools.product(range(p), repeat=len(groups)) if any(u) and u[next(i for i in range(len(u)) if u[i])] == 1]
print('p', p, 'projective reps (this part)', len(reps), 'u', len(us), 'total solves', len(reps) * len(cosets) * len(us), flush=True)
found = 0; t0 = time.time(); nsolve = 0
for n_, tup in enumerate(reps):
    if n_ < start: continue
    for s in cosets:
        B = np.array([[P[tup[k]][i] * s[k] % p for k in range(len(bv))] for i in range(3)], dtype=np.int64)
        if len({tuple(B[:, k]) for k in range(len(bv)) if any(B[:, k])}) == 0: continue
        b = {v: B[:, k] for k, v in enumerate(bv)}
        for u in us:
            ug = dict(zip(groups, u)); nsolve += 1
            A = np.zeros((len(groups) * len(offs), nvar), dtype=np.int64); row = 0
            for g in groups:
                for (i, j) in offs:
                    for x in H:
                        if x[0] == g: A[row, cidx[(x[2], j)]] += b[x[1]][i]
                    A[row, xidx[(i, j)]] -= ug[g]; row += 1
            N = nullspace(A); dim = N.shape[1]
            if dim == 0: continue
            t = sp.symbols('t0:%d' % dim)
            sol = [sum(int(N[k, l]) * t[l] for l in range(dim)) for k in range(nvar)]
            D = sp.Matrix([[sum(int(b[x[1]][i]) * sol[cidx[(x[2], i)]] for x in H if x[0] == g) for g in groups] for i in range(3)] + [[ug[g] for g in groups]])
            poly = sp.Poly(sp.expand(D.det()), *t, modulus=p) if dim else None
            if poly is not None and not poly.is_zero:
                found += 1; print('FOUND Q>=3 over F_%d: B=%s u=%s' % (p, B.tolist(), u), flush=True)
                if found >= 3: sys.exit(0)
    if n_ % 100 == 0: print('progress', n_, '/', len(reps), 'solves', nsolve, 'found', found, round(time.time() - t0), flush=True)
print('DONE p', p, 'reps', len(reps), 'solves', nsolve, 'found', found, round(time.time() - t0), flush=True)
