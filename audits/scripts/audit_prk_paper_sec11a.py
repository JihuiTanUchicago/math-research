#!/usr/bin/env python3
"""Audit run 184: papers/partition_rank_hardness.tex Section 11, first half (cell graphs to Lemma lem:Qsr).
Standard library only.  python3 audits/scripts/audit_prk_paper_sec11a.py
T1  R135 case check: sets of cells pairwise sharing exactly one coordinate, without the excluded quadruple,
    lie in a slice or are a 3-cell star (grid 4x4x4, exhaustive).
T2  F055: labels, nu_ind = 2, the displayed functionals give <3> over Z; the cell graph is not properly coloured.
T3  claw e000 + e111 + e222 + e102: not equivalent to <3> (commutation test, exact over Q); nu_ind = 2.
T4  R142 / R143 elimination step on random instances over F_p.
T5  Lemma lem:Qsr: one round of the construction on random instances over F_p.
"""
import itertools, random
from fractions import Fraction
random.seed(1842)

def share(c, d): return sum(1 for i in range(3) if c[i] == d[i])

def excluded(S):
    S = set(S)
    for e in S:                      # e = (x1, x2, e3); h = (f1, g2, e3)
        for h in S:
            if h[2] == e[2] and h[0] != e[0] and h[1] != e[1]:
                x1, x2, e3 = e; f1, g2 = h[0], h[1]
                for c2 in S:         # (f1, x2, x3)
                    if c2[0] == f1 and c2[1] == x2 and c2[2] != e3 and (x1, g2, c2[2]) in S: return True
    return False
def excluded_any(S):
    # the quadruple up to permuting the three coordinates
    for perm in itertools.permutations(range(3)):
        if excluded([tuple(c[p] for p in perm) for c in S]): return True
    return False

def t1(n=4):
    cells = list(itertools.product(range(n), repeat=3))
    cnt = stars = slices = 0
    def rec(S, cand):
        nonlocal cnt, stars, slices
        if len(S) >= 2:
            cnt += 1
            in_slice = any(len({c[i] for c in S}) == 1 for i in range(3))
            if in_slice: slices += 1
            else:
                if excluded_any(S): return          # not tight; supersets are not tight either
                assert len(S) == 3, S
                # star: a centre agreeing with each cell in two coordinates
                ctr = [x for x in cells if all(share(x, c) == 2 for c in S)]
                assert len(ctr) == 1 and ctr[0] not in S
                stars += 1
        for i, c in enumerate(cand):
            rec(S + [c], [d for d in cand[i+1:] if share(c, d) == 1])
    rec([], cells)
    print("T1 grid", n, ": sets with all pairs sharing exactly one coordinate:", cnt, "; in a slice:", slices,
          "; not in a slice and without the excluded quadruple:", stars, "(all are 3-cell stars)")

def nu_ind(Z):
    Z = list(Z); best = 0
    for r in range(len(Z), 0, -1):
        for S in itertools.combinations(Z, r):
            if any(share(c, d) for c, d in itertools.combinations(S, 2)): continue
            box = [set(c[i] for c in S) for i in range(3)]
            if any(z not in S and all(z[i] in box[i] for i in range(3)) for z in Z): continue
            return r
    return 0

def t2():
    Z = [(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)]
    la, lb, lc = [2,1,-13,-6], [-2,27,-19,-9,-10], [23,8,None,17]
    assert all(la[a] + lb[b] + lc[c] == 0 for a, b, c in Z)
    assert len(set(la)) == 4 and len(set(lb)) == 5 and len({x for x in lc if x is not None}) == 3
    F1 = [{3:1}, {2:1}, {0:1, 1:-1}]; F2 = [{0:1}, {3:1, 4:1}, {2:1}]; F3 = [{1:1}, {0:1}, {3:1}]
    R = {}
    for i, j, k in itertools.product(range(3), repeat=3):
        v = sum(F1[i].get(a, 0) * F2[j].get(b, 0) * F3[k].get(c, 0) for a, b, c in Z)
        if v: R[(i, j, k)] = v
    assert R == {(0,0,0): 1, (1,1,1): 1, (2,2,2): 1}, R
    same3 = [c for c in Z if c[2] == 1]
    print("T2 F055: labels ok, nu_ind =", nu_ind(Z), ", restriction =", R, "; cells with third coordinate 1:", len(same3),
          "(two edges of colour 3 at one cell: the cell graph is not properly edge-coloured)")

def mat(n, ent): 
    M = [[Fraction(0)] * n for _ in range(n)]
    for (i, j), v in ent.items(): M[i][j] = Fraction(v)
    return M
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def t3():
    Z = [(0,0,0),(1,1,1),(2,2,2),(1,0,2)]
    # slices in the first direction: M0 = E00, M1 = E11 + E02, M2 = E22; N = M0 + M1 + M2 = I + E02, N^-1 = I - E02
    M = [mat(3, {(0,0):1}), mat(3, {(1,1):1, (0,2):1}), mat(3, {(2,2):1})]
    Ninv = mat(3, {(0,0):1, (1,1):1, (2,2):1, (0,2):-1})
    A = [mul(m, Ninv) for m in M]
    comm = all(mul(A[i], A[j]) == mul(A[j], A[i]) for i in range(3) for j in range(3))
    print("T3 claw: nu_ind =", nu_ind(Z), "; matrices M_i N^-1 commute:", comm,
          "(entries 0, 1, -1 only, so the failure holds in every characteristic: the tensor is concise and not equivalent to <3>)")
    assert not comm and nu_ind(Z) == 2
    X = mul(A[0], A[2]); Y = mul(A[2], A[0])
    assert X != Y and all(v in (0, 1, -1) for row in X + Y for v in row) and any(abs(x - y) == 1 for rx, ry in zip(X, Y) for x, y in zip(rx, ry))

def rk1(p, u, v, w):
    return {(i, j, k): u[i] * v[j] * w[k] % p for i in range(len(u)) for j in range(len(v)) for k in range(len(w)) if u[i] * v[j] * w[k] % p}
def add(p, *Ts):
    R = {}
    for T in Ts:
        for k, v in T.items():
            R[k] = (R.get(k, 0) + v) % p
            if R[k] == 0: del R[k]
    return R
def apply(p, T, A, B, C):
    """A, B, C: lists of functionals (rows)"""
    R = {}
    for (a, b, c), v in T.items():
        for i, fa in enumerate(A):
            if fa[a] % p == 0: continue
            for j, fb in enumerate(B):
                if fb[b] % p == 0: continue
                for k, fc in enumerate(C):
                    if fc[c] % p == 0: continue
                    R[(i, j, k)] = (R.get((i, j, k), 0) + v * fa[a] * fb[b] * fc[c]) % p
    return {k: v for k, v in R.items() if v}
def unit(r): return {(i, i, i): 1 for i in range(r)}

def t4():
    n = 0
    for trial in range(400):
        p = random.choice([2, 3, 5]); r = random.randint(2, 4)
        rv = lambda: [random.randrange(p) for _ in range(r)]
        u, u1, w, v, v1, w1 = rv(), rv(), rv(), rv(), rv(), rv()
        S = add(p, rk1(p, u, u1, w), rk1(p, u, v1, w1), rk1(p, v, u1, w1))
        if S.get((0, 0, 0), 0) == 0: continue
        nz = [x[0] % p != 0 for x in (u, u1, w1)]
        assert sum(nz) >= 2
        vecs = [u, u1, w1]
        kill = [i for i in range(3) if nz[i]][:2]
        maps = []
        for f in range(3):
            rows = []
            for l in range(1, r):
                row = [0] * r; row[l] = 1
                if f in kill:
                    x = vecs[f]; row[0] = (-x[l] * pow(x[0], p - 2, p)) % p
                rows.append(row)
            maps.append(rows)
        assert apply(p, S, *maps) == {}
        assert apply(p, unit(r), *maps) == unit(r - 1)
        n += 1
    print("T4 elimination step of R142 (two of u_1, u'_1, w'_1 nonzero; S killed; <r> -> <r-1>) on", n, "random stars over F_2, F_3, F_5")

def rref_info(p, vecs, r):
    """information set J and basis (reduced) of the span of vecs in F_p^r"""
    rows = [v[:] for v in vecs]; J = []; basis = []
    for col in range(r):
        piv = next((x for x in rows if x[col] % p), None)
        if piv is None: continue
        inv = pow(piv[col], p - 2, p); piv = [a * inv % p for a in piv]
        rows = [x for x in rows if x is not None]
        new = []
        for x in rows:
            y = [(a - x[col] * b) % p for a, b in zip(x, piv)]
            if any(y): new.append(y)
        basis = [[(a - x[col] * b) % p for a, b in zip(x, piv)] for x in basis] + [piv]
        rows = new; J.append(col)
    return J, basis

def t5():
    n = 0; mpos = 0
    for trial in range(300):
        p = random.choice([2, 3]); r = random.randint(3, 6); s = random.randint(1, 4)
        rv = lambda: [random.randrange(p) for _ in range(r)]
        legs = [[], [], []]; C = {}
        for _ in range(s):
            leg = random.randrange(3) if trial % 3 else 0
            a = rv() if trial % 5 else [1] + [0] * (r - 1)
            M = add(p, rk1(p, [1], rv(), rv()), rk1(p, [1], rv(), rv()))   # a matrix of rank <= 2 in the other two legs
            term = {}
            for (_, j, k), val in M.items():
                for i in range(r):
                    if a[i]:
                        idx = [None, None, None]; idx[leg] = i
                        o = [x for x in range(3) if x != leg]; idx[o[0]] = j; idx[o[1]] = k
                        term[tuple(idx)] = (term.get(tuple(idx), 0) + a[i] * val) % p
            C = add(p, C, term); legs[leg].append(a)
        Js = []; maps = []
        for i in range(3):
            J, basis = rref_info(p, legs[i], r)
            Js.append(set(J))
            Kall = None
            # P_i(e_k) for k in J: minus G_i(e_k), where G_i sends the unit vector of J-coordinate k to the rest of the basis vector with pivot k
            rowsP = {}
            for l in range(r):
                if l in J: continue
                row = [0] * r; row[l] = 1
                for b, col in zip(sorted(basis, key=lambda b: next(c for c in range(r) if b[c])), sorted(J)):
                    row[col] = (-b[l]) % p
                rowsP[l] = row
            maps.append(rowsP)
        K = [k for k in range(r) if all(k not in J for J in Js)]
        fm = [[maps[i][k] for k in K] for i in range(3)]
        assert apply(p, C, *fm) == {}, "C not killed"
        img = apply(p, unit(r), *fm)
        J123 = Js[0] & Js[1] & Js[2]
        Cp = add(p, img, {k: (p - v) % p for k, v in unit(len(K)).items()})
        # C' must be the sum over k in J123 of the rank-one tensors (pi_K P_1 e_k) x (pi_K P_2 e_k) x (pi_K P_3 e_k)
        exp = {}
        for k in J123:
            exp = add(p, exp, rk1(p, [row[k] for row in fm[0]], [row[k] for row in fm[1]], [row[k] for row in fm[2]]))
        assert Cp == exp
        m = len(J123); ls = sum(len(J) for J in Js)
        assert ls <= s and len(K) - m >= r - s
        n += 1; mpos += (m > 0)
    print("T5 Lemma Qsr, one round: C killed, image of <r> = <K> + (|J_123| rank-one terms), |K| - m >= r - s on", n,
          "random instances (", mpos, "with m > 0 )")

t1(); t2(); t3(); t4(); t5()
