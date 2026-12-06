#!/usr/bin/env python3
"""Audit run 56: proofs/MATMUL_333_F2_CLAUDE.md. Standard library only.
(1) rank distribution of nonzero 3 x 3 matrices over F_2 and slice rank 3 rank(X);
(2) LP relaxation of the code bound, solved exactly on orbit-uniform weights (the LP is invariant under
    GL_3 x GL_3, so averaging a solution over the group keeps feasibility and value: 3 variables suffice);
(3) the consequence of the tight-support lemma for rank-one X (B-support = functionals v (x) w)."""
from fractions import Fraction as Fr
import itertools

def rk(m):   # m: 9-bit matrix, rows of 3 bits
    rows = [(m >> (3 * i)) & 7 for i in range(3)]; r = 0
    for b in (4, 2, 1):
        p = next((i for i in range(r, 3) if rows[i] & b), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(3):
            if i != r and rows[i] & b: rows[i] ^= rows[r]
        r += 1
    return r
def mul(x, y):
    X = [[(x >> (3 * i + j)) & 1 for j in range(3)] for i in range(3)]
    Y = [[(y >> (3 * i + j)) & 1 for j in range(3)] for i in range(3)]
    z = 0
    for i in range(3):
        for j in range(3):
            if sum(X[i][k] & Y[k][j] for k in range(3)) & 1: z |= 1 << (3 * i + j)
    return z
R = [rk(m) for m in range(512)]
print("rank distribution:", [sum(1 for m in range(1, 512) if R[m] == k) for k in (1, 2, 3)])
# slice rank: rank of Y -> XY as a 9 x 9 map = 9 - dim kernel
for k in (1, 2, 3):
    X = next(m for m in range(1, 512) if R[m] == k)
    ker = sum(1 for y in range(512) if mul(X, y) == 0)
    print(f"rank(X) = {k}: |ker(Y -> XY)| = {ker}, slice rank = {9 - ker.bit_length() + 1}")
# incidence: functional M (pairing <M, X> = parity of M & X), N[k][j] = #{M of rank j : <M, X> = 1} for X of rank k
N = [[0] * 4 for _ in range(4)]
for k in (1, 2, 3):
    X = next(m for m in range(1, 512) if R[m] == k)
    for M in range(1, 512):
        if bin(M & X).count("1") & 1: N[k][R[M]] += 1
print("N[k][j] (X of rank k, functionals of rank j with value 1):", [N[k][1:] for k in (1, 2, 3)])
cnt = [0, 49, 294, 168]
# minimise 49 w1 + 294 w2 + 168 w3 s.t. sum_j N[k][j] w_j >= 3k, w >= 0 : enumerate vertices
cons = [([Fr(N[k][j]) for j in (1, 2, 3)], Fr(3 * k)) for k in (1, 2, 3)]
cons += [([Fr(int(i == j)) for j in range(3)], Fr(0)) for i in range(3)]
def solve3(A, b):
    M = [A[i][:] + [b[i]] for i in range(3)]
    for c in range(3):
        p = next((i for i in range(c, 3) if M[i][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]
        M[c] = [a / M[c][c] for a in M[c]]
        for i in range(3):
            if i != c: M[i] = [a - M[i][c] * bb for a, bb in zip(M[i], M[c])]
    return [M[i][3] for i in range(3)]
best = None
for tri in itertools.combinations(cons, 3):
    w = solve3([t[0] for t in tri], [t[1] for t in tri])
    if w is None: continue
    if all(sum(a * x for a, x in zip(c[0], w)) >= c[1] for c in cons):
        val = 49 * w[0] + 294 * w[1] + 168 * w[2]
        if best is None or val < best[0]: best = (val, w)
print("LP optimum (orbit-uniform, exact):", best[0], "=", float(best[0]), "weights", best[1])
# (3) B-support of the slice at X = u v^T of the trilinear form tr(XYZ): matrix (Y, Z) -> v^T Y Z u
u, v = (1, 0, 1), (0, 1, 1)
rows = set()
for z in range(512):
    Z = [[(z >> (3 * i + j)) & 1 for j in range(3)] for i in range(3)]
    Zu = [sum(Z[i][j] & u[j] for j in range(3)) & 1 for i in range(3)]
    # functional Y -> v^T Y (Zu): coefficient of Y[i][j] is v[i] * Zu[j]
    rows.add(tuple(v[i] & Zu[j] for i in range(3) for j in range(3)))
print("B-support of the slice at u v^T: size", len(rows), "(dimension 3 iff 8); all of the form v (x) w:",
      all(all(f[3 * i + j] == (v[i] & w[j]) for i in range(3) for j in range(3))
          for f in rows for w in [next(tuple(f[3 * i + j] for j in range(3)) for i in range(3) if v[i])]))
