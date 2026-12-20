#!/usr/bin/env python3
"""Second AI audit, run 324, pass 2 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1076 to 1130
(rounds 645 to 650: R137, star lemma cases of round 647, R138, data of 649, 650).

Companion of audits/scripts/audit_r648_q_fp_pass2.c (which finds the kernel lines used in test 3).
Python 3 standard library only, a few seconds.

  python3 audits/scripts/audit_r645_r650_pass2.py
"""
import itertools, random

random.seed(3240)

# ---------------------------------------------------------------- linear algebra mod p
def inv_mod(M, p):
    n = len(M)
    A = [list(r) + [1 if i == j else 0 for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        pr = next(i for i in range(c, n) if A[i][c] % p)
        A[c], A[pr] = A[pr], A[c]
        iv = pow(A[c][c], -1, p)
        A[c] = [x * iv % p for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[c])]
    return [r[n:] for r in A]


def rank_mod(M, p):
    A = [list(r) for r in M]; r = 0
    ncol = len(A[0])
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], -1, p)
        for i in range(r + 1, len(A)):
            if A[i][c] % p:
                f = A[i][c] * iv
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r


def matmul(X, Y, p):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) % p for j in range(len(Y[0]))] for i in range(len(X))]


def apply3(T, a, b, c, p=None):
    """(a (x) b (x) c) T for matrices a, b, c (rows = functionals); T dict cell -> value."""
    out = {}
    for (x, y, z), val in T.items():
        for i in range(len(a)):
            if a[i][x]:
                for j in range(len(b)):
                    if b[j][y]:
                        for k in range(len(c)):
                            if c[k][z]:
                                out[(i, j, k)] = out.get((i, j, k), 0) + val * a[i][x] * b[j][y] * c[k][z]
    if p:
        out = {k: v % p for k, v in out.items()}
    return {k: v for k, v in out.items() if v}


# ---------------------------------------------------------------- the R138 data
u, v = (1, 0, 0, 0, 0), (1, 0, 1, 1, 1)
up, vp = (0, 0, 1, 0, 1), (0, 1, 1, 0, 1)
w, wp = (0, 0, 1, 1, 1), (0, 1, 0, 1, 0)


def tensor_S():
    S = {}
    for (a, b, c) in [(u, up, w), (u, vp, wp), (v, up, wp)]:
        for i in range(5):
            for j in range(5):
                for k in range(5):
                    if a[i] * b[j] * c[k]:
                        S[(i, j, k)] = S.get((i, j, k), 0) + a[i] * b[j] * c[k]
    return S


def tensor_A():
    A = {(i, i, i): 1 for i in range(5)}
    for cell, val in tensor_S().items():
        A[cell] = A.get(cell, 0) - val
    return {k: x for k, x in A.items() if x}


def unit(n):
    return {(i, i, i): 1 for i in range(n)}


def test_identity():
    print("== Test 1: W (+) A restricts to <5> over Z (lower bound of R138, every field)")
    # W (+) A in format 7 x 7 x 7: W on indices 0, 1 (W = e0 e0 e1 + e0 e1 e0 + e1 e0 e0), A on 2..6
    A = tensor_A()
    T = {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    for (i, j, k), val in A.items():
        T[(i + 2, j + 2, k + 2)] = val
    def mp(c0, c1):
        return [[c0[i], c1[i]] + [1 if l == i else 0 for l in range(5)] for i in range(5)]
    R = apply3(T, mp(u, v), mp(up, vp), mp(wp, w))
    print(f"  integer entries of A: {sorted(set(A.values()))}; cells: {len(A)}; image of W (+) A = <5>: {R == unit(5)}")
    assert R == unit(5)


def kernel_proj(line, p):
    i0 = next(i for i in range(5) if line[i])
    assert line[i0] == 1
    rows = []
    for j in range(5):
        if j != i0:
            r = [0] * 5; r[j] = 1; r[i0] = (-line[j]) % p
            rows.append(r)
    return rows


def explicit_witness(A, lines, p):
    Pa, Pb, Pc = [kernel_proj(l, p) for l in lines]
    q = apply3(A, Pa, Pb, Pc, p)
    sl = [[[q.get((i, j, k), 0) for j in range(4)] for i in range(4)] for k in range(4)]
    ones = []
    for cf in itertools.product(range(p), repeat=4):
        nz = [x for x in cf if x]
        if not nz or nz[0] != 1:
            continue
        M = [[sum(cf[k] * sl[k][i][j] for k in range(4)) % p for j in range(4)] for i in range(4)]
        if rank_mod(M, p) == 1:
            ones.append((cf, M))
    assert len(ones) == 4, len(ones)
    avecs, bvecs = [], []
    for cf, M in ones:
        i = next(i for i in range(4) if any(M[i]))
        b = M[i]                      # row i = a_i * b
        j = next(j for j in range(4) if b[j])
        iv = pow(b[j], -1, p)
        a = [M[r][j] * iv % p for r in range(4)]
        assert all(M[r][c] == a[r] * b[c] % p for r in range(4) for c in range(4))
        avecs.append(a); bvecs.append(b)
    Am = [[avecs[i][r] for i in range(4)] for r in range(4)]   # columns a_i
    Bm = [[bvecs[i][r] for i in range(4)] for r in range(4)]
    L, Rt = inv_mod(Am, p), inv_mod(Bm, p)
    # s_k = sum_i C[k][i] a_i b_i^T ; L s_k Rt^T = diag(C[k])
    C = []
    for k in range(4):
        D = matmul(matmul(L, sl[k], p), [list(r) for r in zip(*Rt)], p)
        assert all(D[i][j] == 0 for i in range(4) for j in range(4) if i != j)
        C.append([D[i][i] for i in range(4)])
    G = inv_mod(C, p)   # G C = identity: sum_k G[l][k] C[k][i] = delta_{l i}
    al, be, ga = matmul(L, Pa, p), matmul(Rt, Pb, p), matmul(G, Pc, p)
    return al, be, ga


def is_unit5(A, p):
    sl = [[[A.get((i, j, k), 0) % p for j in range(5)] for i in range(5)] for k in range(5)]
    if rank_mod([[x for row in s for x in row] for s in sl], p) < 5:
        return False, "slices dependent"
    cnt = 0
    for cf in itertools.product(range(p), repeat=5):
        nz = [x for x in cf if x]
        if not nz or nz[0] != 1:
            continue
        M = [[sum(cf[k] * sl[k][i][j] for k in range(5)) % p for j in range(5)] for i in range(5)]
        cnt += rank_mod(M, p) == 1
    return cnt == 5, f"{cnt} projective rank-one points in the slice span"


def test_f3():
    print("== Test 2: the R138 tensor over F_3 (round 649 left 'Q(A) >= 4' undecided)")
    p = 3
    A = {k: x % p for k, x in tensor_A().items() if x % p}
    lines = [(1, 2, 0, 2, 0), (0, 1, 1, 0, 1), (0, 0, 1, 0, 2)]   # first hit of the C program
    al, be, ga = explicit_witness(A, lines, p)
    R = apply3(A, al, be, ga, p)
    print("  explicit maps F_3^5 -> F_3^4 (rows = functionals):")
    for name, M in (("alpha", al), ("beta ", be), ("gamma", ga)):
        print(f"    {name} = {M}")
    print(f"  (alpha (x) beta (x) gamma) A = <4> over F_3: {R == unit(4)}   => Q_F3(A) >= 4")
    assert R == unit(4)
    # the same maps applied to the integer tensor, reduced mod 3 afterwards (independent recomputation)
    R2 = apply3(tensor_A(), al, be, ga)
    R2 = {k: x % 3 for k, x in R2.items() if x % 3}
    assert R2 == unit(4)
    ok, why = is_unit5(A, p)
    print(f"  A equivalent to <5> over F_3: {ok} ({why})   => Q_F3(A) = 4 exactly")
    assert not ok
    ok2, why2 = is_unit5({k: x % 2 for k, x in tensor_A().items() if x % 2}, 2)
    print(f"  (A equivalent to <5> over F_2: {ok2}; {why2})")
    okc, whyc = is_unit5(unit(5), 3)
    assert okc
    print("  consequence: over F_3, Q(W (+) A) = 5 = Q(W) + Q(A): no superadditivity for this A; R138 is an F_2 phenomenon")
    # do the same maps work in other characteristics?  (they are F_3 maps; only a curiosity)


def test_star_cases():
    print("== Test 3: proved cases (i), (ii) of the star lemma (round 647), as stated, on random stars")
    n = 0
    for p in (2, 3, 5):
        for _ in range(300):
            r = random.randint(2, 5)
            vec = lambda: [random.randrange(p) for _ in range(r)]
            U, V, U2, V2, W1, W2 = vec(), vec(), vec(), vec(), vec(), vec()   # u, v, u', v', w, w'
            S = {}
            for (a, b, c) in [(U, U2, W1), (U, V2, W2), (V, U2, W2)]:
                for i in range(r):
                    for j in range(r):
                        for k in range(r):
                            if a[i] * b[j] * c[k] % p:
                                S[(i, j, k)] = (S.get((i, j, k), 0) + a[i] * b[j] * c[k]) % p
            T = {(i, i, i): 1 for i in range(r)}
            for cell, val in S.items():
                T[cell] = (T.get(cell, 0) - val) % p
            T = {k: x for k, x in T.items() if x}
            def killer(x, i0):
                iv = pow(x[i0], -1, p)
                return [[(1 if l == j else 0) - (x[j] * iv if l == i0 else 0) for l in range(r)] for j in range(r) if j != i0]
            def proj(i0):
                return [[1 if l == j else 0 for l in range(r)] for j in range(r) if j != i0]
            done = False
            # case (i): two of u, u', w' with a common support index
            for (kill, pos) in (((U, U2), (0, 1)), ((U, W2), (0, 2)), ((U2, W2), (1, 2))):
                for i0 in range(r):
                    if kill[0][i0] and kill[1][i0] and not done:
                        maps = [proj(i0)] * 3
                        maps = list(maps)
                        maps[pos[0]] = killer(kill[0], i0); maps[pos[1]] = killer(kill[1], i0)
                        R = apply3(T, maps[0], maps[1], maps[2], p)
                        assert R == unit(r - 1), (p, r, U, V, U2, V2, W1, W2)
                        done = True
            # case (ii): one of u, u', w' is zero: S = x (x) y (x) z has rank <= 1
            if not done:
                if not any(U):
                    x = V
                elif not any(U2) or not any(W2):
                    x = U
                else:
                    continue
                if any(x):
                    i0 = next(i for i in range(r) if x[i])
                    R = apply3(T, killer(x, i0), proj(i0), proj(i0), p)
                else:
                    R = apply3(T, proj(0), proj(0), proj(0), p)
                assert R == unit(r - 1), (p, r, U, V, U2, V2, W1, W2)
                done = True
            n += done
    print(f"  {n} random stars over F_2, F_3, F_5 (r = 2 to 5) falling under (i) or (ii): the stated functionals give <r-1> in all")


def test_r137():
    print("== Test 4: R137 (combinatorial identities): nu_ind = alpha = |V| - nu = slice covering number")
    n = 0
    for _ in range(300):
        # disjoint union of paths and even cycles with a proper 3-edge-colouring in which every vertex
        # misses a colour: a path / even cycle coloured with two colours alternately
        cells = []; cnt = [0, 0, 0]
        comps = random.randint(1, 3)
        for _ in range(comps):
            L = random.randint(1, 5)
            cyc = random.random() < 0.4 and L >= 4 and L % 2 == 0
            c1, c2 = random.sample(range(3), 2)
            vs = [[None] * 3 for _ in range(L)]
            m = L if cyc else L - 1
            for e in range(m):
                f = c1 if e % 2 == 0 else c2
                a, b = e, (e + 1) % L
                vs[a][f] = vs[b][f] = cnt[f]; cnt[f] += 1
            for x in vs:
                for f in range(3):
                    if x[f] is None:
                        x[f] = cnt[f]; cnt[f] += 1
            cells += [tuple(x) for x in vs]
        N = len(cells)
        if N > 12:
            continue
        adj = [[sum(a[f] == b[f] for f in range(3)) for b in cells] for a in cells]
        assert all(adj[i][j] <= 1 for i in range(N) for j in range(N) if i != j)
        alpha = nuind = 0
        for mset in range(1 << N):
            S = [i for i in range(N) if mset >> i & 1]
            if any(adj[i][j] for i in S for j in S if i < j):
                continue
            alpha = max(alpha, len(S))
            box = [set(cells[i][f] for i in S) for f in range(3)]
            if all(i in S or not all(cells[i][f] in box[f] for f in range(3)) for i in range(N)):
                nuind = max(nuind, len(S))
        # slice covering number: minimum number of coordinate values covering all cells
        vals = sorted(set((f, c[f]) for c in cells for f in range(3)))
        cover = {val: sum(1 << i for i in range(N) if cells[i][val[0]] == val[1]) for val in vals}
        INF = 99
        best = [INF] * (1 << N); best[0] = 0
        for mset in range(1 << N):
            if best[mset] == INF:
                continue
            i = next((i for i in range(N) if not mset >> i & 1), None)
            if i is None:
                continue
            for f in range(3):
                nm = mset | cover[(f, cells[i][f])]
                if best[nm] > best[mset] + 1:
                    best[nm] = best[mset] + 1
        assert alpha == nuind == best[(1 << N) - 1], (cells, alpha, nuind, best[-1])
        n += 1
    print(f"  {n} random supports (paths and even cycles, at most 12 cells): the three numbers agree, so "
          f"alpha <= Q <= sr <= covering number forces Q = alpha")
    # odd cycle control: C5 has alpha = 2 and covering number 3
    print("  (odd cycles: covering number = alpha + 1, as the text says; not tested here)")


if __name__ == "__main__":
    test_identity()
    test_f3()
    test_star_cases()
    test_r137()
    print("ALL TESTS PASSED")
