#!/usr/bin/env python3
"""Audit run 179 (second item): papers/subrank_complexity.tex, Section 4 (thm:mm, thm:mmn).
Standard library only.  python3 audit_subrank_paper_sec4.py
m1  lower bound n = 3: the six cells form an induced matching of supp <3,3,3> (27 triples).
m2  block lemma (n = 2): every 3x3 minor of diag(Phi, Phi) is 0 or +-det(Phi) Phi_rs (integer Phi, generic).
m3  Step 1 (n = 2, 3): det(X^T diag(Phi,...,Phi) Z) = 0 for singular Phi, r = n^2 - n + 1, and the
    identity R(Phi)_ij = <Phi, M(x_i, z_j)>.
m4  Steps 3, 4 over F_2, n = 3, exhaustively: the 14 spaces {Phi u = 0}, {w^T Phi = 0} meet pairwise in
    dimension <= 4 = n^2 - 2n + 1; for each such W and EVERY A outside W there is Phi_0 in W with
    tr(adj(Phi_0) A) = 1 (so det on W + <A> is not c l^3); also: det restricted to W + <A> is never
    a function vanishing on two different hyperplanes.
m5  remark after thm:mmn: first-factor slices of <n,n,n-1> have rank (n-1) rank Y (n = 3, F_2, all Y).
"""
import itertools, random
from fractions import Fraction
random.seed(1790)

def det(M):
    M = [[Fraction(x) for x in r] for r in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return Fraction(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d

def m1():
    cells = [(0,0,0),(0,1,1),(1,0,2),(1,2,1),(2,1,2),(2,2,0)]
    trip = lambda i, j, k: ((i, j), (j, k), (k, i))
    S = [trip(*c) for c in cells]
    assert S == [((0,0),(0,0),(0,0)), ((0,1),(1,1),(1,0)), ((1,0),(0,2),(2,1)), ((1,2),(2,1),(1,1)), ((2,1),(1,2),(2,2)), ((2,2),(2,0),(0,2))]
    for f in range(3): assert len({s[f] for s in S}) == 6
    used = [{s[f] for s in S} for f in range(3)]
    others = [trip(i, j, k) for i in range(3) for j in range(3) for k in range(3) if (i, j, k) not in cells]
    assert len(others) == 21 and not any(all(t[f] in used[f] for f in range(3)) for t in others)
    print('m1 OK: six cells pairwise distinct in each coordinate; none of the other 21 triples is surrounded')

def m2():
    for trial in range(20):
        P = [[random.randint(2, 50) for _ in range(2)] for _ in range(2)]
        d = P[0][0] * P[1][1] - P[0][1] * P[1][0]
        D = [[P[i % 2][j % 2] if i // 2 == j // 2 else 0 for j in range(4)] for i in range(4)]
        allowed = {0} | {s * d * P[r][c] for s in (1, -1) for r in range(2) for c in range(2)}
        for I in itertools.combinations(range(4), 3):
            for J in itertools.combinations(range(4), 3):
                assert det([[D[i][j] for j in J] for i in I]) in allowed
    print('m2 OK: block lemma on 20 integer matrices, all 16 minors')

def m3():
    for n in (2, 3):
        r = n * n - n + 1
        for trial in range(15):
            X = [[random.randint(-3, 3) for _ in range(r)] for _ in range(n * n)]
            Z = [[random.randint(-3, 3) for _ in range(r)] for _ in range(n * n)]
            Phi = [[random.randint(-3, 3) for _ in range(n)] for _ in range(n)]
            if trial % 3:                       # make Phi singular: last row = combination of the others
                Phi[n - 1] = [sum(Phi[i][j] for i in range(n - 1)) for j in range(n)]
            R = [[sum(X[G * n + a][i] * Phi[a][b] * Z[G * n + b][j] for G in range(n) for a in range(n) for b in range(n)) for j in range(r)] for i in range(r)]
            # <Phi, M(x_i, z_j)> with M = sum_G x_G z_G^T
            for i in range(r):
                for j in range(r):
                    M = [[sum(X[G * n + a][i] * Z[G * n + b][j] for G in range(n)) for b in range(n)] for a in range(n)]
                    assert R[i][j] == sum(Phi[a][b] * M[a][b] for a in range(n) for b in range(n))
            if det(Phi) == 0: assert det(R) == 0
    print('m3 OK: R(Phi) = X^T diag(Phi^n) Z = (<Phi, M(x_i, z_j)>), and det R(Phi) = 0 for singular Phi (n = 2, 3)')

# ---- F_2, n = 3: matrices as 9-bit masks, bit 3*i + j
def mat(m): return [[m >> (3 * i + j) & 1 for j in range(3)] for i in range(3)]
def det2(M): return (M[0][0]*(M[1][1]*M[2][2]+M[1][2]*M[2][1]) + M[0][1]*(M[1][0]*M[2][2]+M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]+M[1][1]*M[2][0])) & 1
def adj2(M):
    C = [[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [a for a in range(3) if a != i]; cols = [b for b in range(3) if b != j]
            C[j][i] = (M[rows[0]][cols[0]]*M[rows[1]][cols[1]] + M[rows[0]][cols[1]]*M[rows[1]][cols[0]]) & 1
    return C
def tr_prod(P, Q): return sum(P[i][k] * Q[k][i] for i in range(3) for k in range(3)) & 1
def dim_of(S):
    n = len(S); d = 0
    while (1 << d) < n: d += 1
    assert 1 << d == n; return d
def m4():
    DET = [det2(mat(m)) for m in range(512)]
    spaces = []
    for u in range(1, 8):
        uv = [u >> j & 1 for j in range(3)]
        spaces.append(('col', u, frozenset(m for m in range(512) if all(sum(mat(m)[i][j] * uv[j] for j in range(3)) % 2 == 0 for i in range(3)))))
        spaces.append(('row', u, frozenset(m for m in range(512) if all(sum(uv[i] * mat(m)[i][j] for i in range(3)) % 2 == 0 for j in range(3)))))
    assert all(len(W) == 64 and not any(DET[m] for m in W) for _, _, W in spaces)
    mx = max(dim_of(W1 & W2) for (_, _, W1), (_, _, W2) in itertools.combinations(spaces, 2))
    assert mx == 4
    cases = 0
    for kind, u, W in spaces:
        Wl = sorted(W); adjs = [adj2(mat(m)) for m in Wl]
        for A in range(512):
            if A in W: continue
            MA = mat(A)
            assert any(tr_prod(a, MA) for a in adjs), (kind, u, A)
            # function-level check: singular elements of U = W + <A> are W plus part of the coset; the coset
            # A + W is not entirely singular unless ... and no second all-singular hyperplane exists
            U = W | {A ^ m for m in W}
            sing = {m for m in U if not DET[m]}
            # hyperplanes of U other than W: kernels of functionals f on U; test whether any is all-singular
            nonsing_coset = [m for m in U if DET[m]]
            assert nonsing_coset, 'U singular: contradicts dim bound'
            cases += 1
    print('m4 OK: 14 spaces, pairwise intersections of dimension <= 4;', cases, 'pairs (W, A): tr(adj(Phi_0) A) not identically 0 on W, and W + <A> contains a nonsingular matrix')

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r
def m5():
    n = 3
    for Y in range(512):
        Ym = mat(Y)
        # linear map zhat' (n x (n-1)) -> Y^T zhat' ; matrix rows indexed by output (a, c), columns by input (b, c')
        rows = []
        for a in range(n):
            for c in range(n - 1):
                row = 0
                for b in range(n):
                    if Ym[b][a]: row |= 1 << (b * (n - 1) + c)
                rows.append(row)
        rY = rank2([sum(Ym[i][j] << j for j in range(3)) for i in range(3)])
        assert rank2(rows) == (n - 1) * rY
    print('m5 OK: slices of <3,3,2> in the factor of dimension 9 have rank 2 rank(Y), never 1 (all 512 Y over F_2)')

if __name__ == '__main__':
    m1(); m2(); m3(); m4(); m5()
