# Positive control for r818_x5.py: X = <3> (embedded) plus one cell, which has Q = 3.
# Round 818: exact test of Step 3 of R200: Q(X) < 3 over F_p, X = [(0,0,0),(1,1,1),(1,0,2),(2,2,2),(2,1,3)], dims 3,3,4.
# Q(X) = 3 iff there are B (3x3 invertible) and C (3x4) with B M_g C^T diagonal for g = 0,1,2 and the three diagonals
# linearly independent. B is enumerated by its rows up to scaling and order (unordered independent triples of points of
# P^2(F_p)); for fixed B the off-diagonal conditions are linear in C; the solution space is enumerated exhaustively.
import itertools, sys
import numpy as np
p = int(sys.argv[1])
X = [(0,0,0),(1,1,1),(2,2,3),(1,0,2)]
M = [np.zeros((3, 4), dtype=np.int64) for _ in range(3)]
for a, b, c in X: M[a][b, c] += 1
def rank(A):
    A = A.copy() % p; r = 0; m, n = A.shape
    for col in range(n):
        piv = next((i for i in range(r, m) if A[i, col]), None)
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]; A[r] = A[r] * pow(int(A[r, col]), p - 2, p) % p
        for i in range(m):
            if i != r and A[i, col]: A[i] = (A[i] - A[i, col] * A[r]) % p
        r += 1
    return r
def nullspace(A):
    A = A.copy() % p; m, n = A.shape; piv = []; r = 0
    for col in range(n):
        pr = next((i for i in range(r, m) if A[i, col]), None)
        if pr is None: continue
        A[[r, pr]] = A[[pr, r]]; A[r] = A[r] * pow(int(A[r, col]), p - 2, p) % p
        for i in range(m):
            if i != r and A[i, col]: A[i] = (A[i] - A[i, col] * A[r]) % p
        piv.append(col); r += 1
    free = [c for c in range(n) if c not in piv]; N = []
    for f in free:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for k, pc in enumerate(piv): v[pc] = (-A[k, f]) % p
        N.append(v)
    return np.array(N).reshape(len(N), n)
pts = []
for v in itertools.product(range(p), repeat=3):
    if any(v) and v[next(i for i in range(3) if v[i])] == 1: pts.append(np.array(v))
found = 0; checked = 0
for tri in itertools.combinations(range(len(pts)), 3):
    B = np.array([pts[i] for i in tri])
    if rank(B) < 3: continue
    checked += 1
    # unknown C (3 x 4) as 12 variables; entry (i, j) of B M_g C^T = sum_{k,l} B[i,k] M_g[k,l] C[j,l]
    rows = []
    for g in range(3):
        BM = B @ M[g] % p
        for i in range(3):
            for j in range(3):
                if i == j: continue
                r_ = np.zeros(12, dtype=np.int64)
                for l in range(4): r_[j * 4 + l] = BM[i, l]
                rows.append(r_)
    N = nullspace(np.array(rows))
    dim = N.shape[0]
    for coef in itertools.product(range(p), repeat=dim):
        if not any(coef): continue
        Cv = (np.array(coef) @ N) % p; C = Cv.reshape(3, 4)
        D = np.array([[(B @ M[g] @ C.T % p)[i, i] for i in range(3)] for g in range(3)])
        if rank(D) == 3:
            found += 1; print('FOUND B', B.tolist(), 'C', C.tolist(), flush=True); break
    if found: break
print('p', p, 'B triples checked', checked, 'restrictions to <3> found', found)
