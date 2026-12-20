#!/usr/bin/env python3
"""Auditor script, run 307 (2026-12-20), pass 2 of proofs/FPT_INFINITE_FIELDS_CLAUDE.md (R235).
Standard library only.
Mode proj: the sequential projection lemma executed at general order d (pass 1: k = 2, d = 3 only):
           planted witness with nonzero off-diagonal vectors, factors projected in the order d, 1, ..., d-1,
           new witness rows solved by linear algebra, final check by multiplying out.  Field F_P, P = 32003.
Mode inj : Remark (1): number of linear maps F_q^n -> F_q^m injective on a fixed r-dimensional subspace,
           exhaustive, against q^(mn) prod_{i = m-r+1..m} (1 - q^-i).
Mode neg : converse direction: projections never create a witness (exact Q >= 2 by brute force over F_2).
"""
import sys, itertools, random
sys.dont_write_bytecode = True
P = 32003

def idx(dims):
    return itertools.product(*[range(n) for n in dims])

def mode_mul(T, dims, f, M, p):
    """apply the matrix M (rows x dims[f]) in factor f; T is a dict index -> value."""
    out = {}
    for I, v in T.items():
        for r, row in enumerate(M):
            c = row[I[f]]
            if c:
                J = I[:f] + (r,) + I[f + 1:]
                out[J] = (out.get(J, 0) + c * v) % p
    nd = list(dims); nd[f] = len(M)
    return {I: v for I, v in out.items() if v}, nd

def solve(rows, rhs, p):
    """solve x . rows[t] = rhs[t] for all t (x a vector); returns x or None."""
    n = len(rows[0]); A = [list(r) + [b] for r, b in zip(rows, rhs)]; rk = 0; piv = []
    for c in range(n):
        q = next((i for i in range(rk, len(A)) if A[i][c]), None)
        if q is None: continue
        A[rk], A[q] = A[q], A[rk]; inv = pow(A[rk][c], p - 2, p); A[rk] = [v * inv % p for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]:
                g = A[i][c]; A[i] = [(u - g * v) % p for u, v in zip(A[i], A[rk])]
        piv.append(c); rk += 1
    if any(A[i][n] for i in range(rk, len(A))): return None
    x = [0] * n
    for i, c in enumerate(piv): x[c] = A[i][n]
    return x

def rank(rows, p):
    A = [list(r) for r in rows]; rk = 0
    for c in range(len(A[0])):
        q = next((i for i in range(rk, len(A)) if A[i][c]), None)
        if q is None: continue
        A[rk], A[q] = A[q], A[rk]; inv = pow(A[rk][c], p - 2, p); A[rk] = [v * inv % p for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]:
                g = A[i][c]; A[i] = [(u - g * v) % p for u, v in zip(A[i], A[rk])]
        rk += 1
    return rk

def run_proj(k, d, n, kind, trials, seed):
    random.seed(seed); m = k ** (d - 1); p = P
    bad_steps = fails = 0; dimU = []
    for _ in range(trials):
        dims = [n] * d
        # planted: <k> on the first k coordinates plus random cells that vanish on [k]^d
        T = {}
        for I in idx(dims):
            if all(i < k for i in I):
                if len(set(I)) == 1: T[I] = 1
            elif random.random() < 0.6: T[I] = random.randrange(1, p)
        A = [[[1 if j == i else 0 for j in range(n)] for i in range(k)] for _ in range(d)]
        ok = True
        for f in [d - 1] + list(range(d - 1)):
            W = T; wd = dims
            for g in range(d):
                if g != f: W, wd = mode_mul(W, wd, g, A[g], p)
            others = [g for g in range(d) if g != f]
            vec = {}
            for I, v in W.items():
                key = tuple(I[g] for g in others); vec.setdefault(key, [0] * dims[f])[I[f]] = v
            keys = list(itertools.product(range(k), repeat=d - 1))
            vs = [vec.get(K, [0] * dims[f]) for K in keys]
            r = rank(vs, p); dimU.append(r)
            mm = min(m, dims[f])
            if kind == "random":
                N = 2 * d * m; pi = [[random.randrange(1, N + 1) for _ in range(dims[f])] for _ in range(mm)]
            else:
                D = (dims[f] - 1) * m * (m + 1) // 2; t = random.randrange(2, D + 1)
                pi = [[pow(t, i * j, p) for j in range(dims[f])] for i in range(1, mm + 1)]
            pv = [[sum(a * b for a, b in zip(row, v)) % p for row in pi] for v in vs]
            if rank(pv, p) < r: bad_steps += 1
            newA = []
            for l in range(k):
                x = solve(pv, [1 if K == (l,) * (d - 1) else 0 for K in keys], p)
                if x is None: ok = False; break
                newA.append(x)
            if not ok: break
            T, dims = mode_mul(T, dims, f, pi, p); A[f] = newA
        if ok:
            R = T; rd = dims
            for g in range(d): R, rd = mode_mul(R, rd, g, A[g], p)
            ok = R == {(l,) * d: 1 for l in range(k)} and all(x <= m for x in dims)
        if not ok: fails += 1
    print("%s maps, k = %d, d = %d, format %d^%d -> at most %d per factor over F_%d: %d trials, dim U in [%d, %d], "
          "non-injective steps %d, final witness check failed %d" % (kind, k, d, n, d, m, p, trials, min(dimU), max(dimU), bad_steps, fails))

def run_inj():
    for q, n, m, r in [(2, 4, 2, 2), (2, 4, 3, 2), (2, 3, 3, 3), (3, 3, 2, 2), (3, 3, 2, 1), (2, 5, 2, 2)]:
        random.seed(q * 100 + n * 10 + m + r)
        while True:
            B = [[random.randrange(q) for _ in range(n)] for _ in range(r)]
            if rank(B, q) == r: break
        cnt = 0
        for flat in itertools.product(range(q), repeat=m * n):
            pi = [flat[i * n:(i + 1) * n] for i in range(m)]
            img = [[sum(a * b for a, b in zip(row, v)) % q for row in pi] for v in B]
            if rank(img, q) == r: cnt += 1
        num = q ** (m * n)
        for i in range(m - r + 1, m + 1): num = num * (q ** i - 1) // q ** i
        print("F_%d, n = %d, m = %d, r = %d: injective maps %d of %d, formula %d, density %.4f (>= 0.2887: %s)"
              % (q, n, m, r, cnt, q ** (m * n), num, cnt / q ** (m * n), cnt / q ** (m * n) >= 0.2887))
        assert cnt == num

def q_ge2_f2(T, dims):
    """exact: Q_{F_2}(T) >= 2 for a 3-tensor, by the witness characterisation (rows of A, B enumerated)."""
    n1, n2, n3 = dims
    def vecs(n): return [v for v in itertools.product(range(2), repeat=n) if any(v)]
    def contract(x, y):
        out = [0] * n3
        for (i, j, l), v in T.items():
            if x[i] and y[j]: out[l] ^= 1
        return out
    for x1, x2 in itertools.combinations(vecs(n1), 2):
        for y1, y2 in itertools.permutations(vecs(n2), 2):
            v11, v22, v12, v21 = contract(x1, y1), contract(x2, y2), contract(x1, y2), contract(x2, y1)
            off = rank([v12, v21], 2)
            if rank([v12, v21, v11, v22], 2) == off + 2: return True
    return False

def run_neg():
    random.seed(3072); made = 0; viol = 0; yes = 0
    while made < 150:
        dims = [3, 3, 3]
        T = {I: 1 for I in idx(dims) if random.random() < 0.3}
        big = q_ge2_f2(T, dims)
        Tp, dp = T, dims
        for f in range(3):
            pi = [[random.randrange(2) for _ in range(dp[f])] for _ in range(2)]
            Tp, dp = mode_mul(Tp, dp, f, pi, 2)
        small = q_ge2_f2(Tp, dp) if Tp else False
        made += 1; yes += small
        if small and not big: viol += 1
    print("converse over F_2: 150 random 3 x 3 x 3 tensors projected to 2 x 2 x 2, projected Q >= 2 in %d cases, "
          "violations of Q(projection) <= Q(T): %d" % (yes, viol))

mode = sys.argv[1]
if mode == "proj":
    run_proj(2, 3, 7, "random", 20, 1); run_proj(2, 3, 7, "vandermonde", 20, 2)
    run_proj(3, 3, 11, "random", 4, 3); run_proj(3, 3, 11, "vandermonde", 4, 4)
    run_proj(2, 4, 9, "random", 4, 5); run_proj(2, 4, 9, "vandermonde", 4, 6)
elif mode == "inj": run_inj()
elif mode == "neg": run_neg()
