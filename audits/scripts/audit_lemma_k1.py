#!/usr/bin/env python3
"""Second AI audit of proofs/LEMMA_K1_CLAUDE.md (R207, R208, converse of round 853).  Standard library only.
T1  R186 both directions and R207 on random instances mod p: M_g = D_g + u_g X.
T2  R208 (1) as written is false when |supp u| = 1: explicit tight support, X != 0, group 3 deletable with the same B, C.
T3  with X != 0: column p of the (unique) A is zero iff u is a multiple of e_p (random instances).
"""
import random, itertools
P = 101; rnd = random.Random(7)
def solve(rows, rhs):
    """solve x * rows = rhs over F_P (rows: list of vectors); return list of all-solution info (solution or None, nullity)"""
    m, n = len(rows), len(rows[0])
    # unknown x in F^m: sum_i x_i rows[i] = rhs  -> matrix n x m
    A = [[rows[i][j] for i in range(m)] + [rhs[j]] for j in range(n)]
    piv = []; r = 0
    for c in range(m):
        pr = next((i for i in range(r, n) if A[i][c] % P), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]; inv = pow(A[r][c], P - 2, P); A[r] = [a * inv % P for a in A[r]]
        for i in range(n):
            if i != r and A[i][c] % P: f = A[i][c]; A[i] = [(a - f * b) % P for a, b in zip(A[i], A[r])]
        piv.append(c); r += 1
    if any(A[i][m] % P for i in range(r, n)): return None, m - r
    x = [0] * m
    for i, c in enumerate(piv): x[c] = A[i][m]
    return x, m - r
def det(M):
    M = [r[:] for r in M]; n = len(M); d = 1
    for c in range(n):
        pr = next((i for i in range(c, n) if M[i][c] % P), None)
        if pr is None: return 0
        if pr != c: M[c], M[pr] = M[pr], M[c]; d = -d
        d = d * M[c][c] % P; inv = pow(M[c][c], P - 2, P)
        for i in range(c + 1, n):
            f = M[i][c] * inv % P; M[i] = [(a - f * b) % P for a, b in zip(M[i], M[c])]
    return d % P
def flat(M): return [x for r in M for x in r]
def unit(k, r): return [1 if (i == k and j == k) else 0 for i in range(r) for j in range(r)]

def instance(d, usupp, xzero=False, singular=False):
    r = d - 1
    D = [[rnd.randrange(P) for _ in range(r)] for _ in range(d)]           # diagonals
    u = [rnd.randrange(1, P) if g in usupp else 0 for g in range(d)]
    if singular:   # make [D; u] singular: last column = combination of the others (including u)
        co = [rnd.randrange(P) for _ in range(d - 1)]
        D[d - 1] = [sum(co[g] * D[g][k] for g in range(d - 1)) % P for k in range(r)]
        u[d - 1] = sum(co[g] * u[g] for g in range(d - 1)) % P
    X = [[0 if (i == j or xzero) else rnd.randrange(P) for j in range(r)] for i in range(r)]
    M = [[[(D[g][i] if i == j else u[g] * X[i][j]) % P for j in range(r)] for i in range(r)] for g in range(d)]
    N = [[D[g][k] for g in range(d)] for k in range(r)] + [u]
    return D, u, X, M, N

ok186 = ok207 = ok3 = True; n1 = 0
for trial in range(400):
    d = rnd.choice([3, 4, 5]); r = d - 1
    usupp = set(rnd.sample(range(d), rnd.randint(1, d)))
    D, u, X, M, N = instance(d, usupp, singular=(trial % 4 == 0))
    dN = det(N)
    sols = [solve([flat(M[g]) for g in range(d)], unit(k, r)) for k in range(r)]
    exists = all(s[0] is not None for s in sols)
    if any(x for row in X for x in row) and any(u):
        ok186 &= exists == (dN != 0)       # with X != 0 and u != 0 the pair (u, X) is forced up to scaling
    else:
        ok186 &= (not dN) or exists
    if dN:
        n1 += 1
        h = next(g for g in range(d) if u[g]); ih = pow(u[h], P - 2, P)
        Mp = [[[(M[g][i][j] - u[g] * ih * M[h][i][j]) % P for j in range(r)] for i in range(r)] for g in range(d) if g != h]
        ok207 &= all(Mp[g][i][j] == 0 for g in range(r) for i in range(r) for j in range(r) if i != j)
        ok207 &= det([[Mp[g][k][k] for g in range(r)] for k in range(r)]) != 0
        if any(x for row in X for x in row):
            assert all(s[1] == 0 for s in sols)   # M_g independent: A unique
            A = [s[0] for s in sols]
            for p in range(d):
                ok3 &= all(A[k][p] == 0 for k in range(r)) == (usupp == {p})
print("T1 R186 (existence of A iff det != 0):", ok186, " R207 (merged matrices diagonal, independent):", ok207, " instances with det != 0:", n1)
print("T3 X != 0: zero column p of A iff supp u = {p}:", ok3)

# T2: cells (1,a1,c1), (2,a2,c2), (3,a1,c2); B, C select a1,a2 and c1,c2
cells = [(0, 0, 0), (1, 1, 1), (2, 0, 1)]
M = [[[0, 0], [0, 0]] for _ in range(3)]
for g, v, w in cells: M[g][v][w] += 1
labels = ({0: 0, 1: -4, 2: -3}, {0: 0, 1: 1}, {0: 0, 1: 3})
tight = all(labels[0][g] + labels[1][v] + labels[2][w] == 0 for g, v, w in cells) and all(len(set(l.values())) == len(l) for l in labels)
A = [[1, 0, 0], [0, 1, 0]]
full = all([[sum(A[k][g] * M[g][i][j] for g in range(3)) for j in range(2)] for i in range(2)] == [[1 if i == j == k else 0 for j in range(2)] for i in range(2)] for k in range(2))
indep = solve([flat(m) for m in M], [0, 0, 0, 0])[1] == 0
print("T2 counterexample to 'X != 0 => no group can be deleted keeping B, C':")
print("   M_1, M_2, M_3 =", M, " tight:", tight, " M_g independent:", indep, " X = offdiag(M_3) != 0, u = e_3;")
print("   A =", A, "restricts to <2> with column 3 zero:", full)
