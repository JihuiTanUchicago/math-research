#!/usr/bin/env python3
"""Second pass, papers/additivity_small_cases.tex (audit run 336).

Strengths of the 11 nonzero GL_7(F_2)-classes of cubics in 7 variables WITHOUT SAT.
Written from the definitions only (no code shared with pass 1 or with the author).

Algebra: squarefree commutative algebra over F_2; an element is a set of bitmask monomials.
s(T) = least t with  a T = sum_{k<=t} (a l_k + A_k)(a m_k + B_k).

s(T) <= 1 (T != 0) decided exactly:
  the forms l, m span a killer K of dimension <= 2.  dim 1: s = 1.  dim 2: only span(l, m) matters
  ((al+A)(am+B) = (al+A)(a(l+m)+A+B)); in coordinates Y0 = l, Y1 = m, y = the other variables,
      T = Y0 Y1 L + Y0 Q0 + Y1 Q1,
      A = alpha Y0Y1 + Y0 A0 + Y1 A1 + A',   B = beta Y0Y1 + Y0 B0 + Y1 B1 + B',
  and  T = l B + m A, A B = 0  is equivalent to
      B' = Q0, A' = Q1, A0 + B1 = L, Q0 Q1 = 0, A0 Q0 + B0 Q1 = 0, A1 Q0 + B1 Q1 = 0,
      A0 B1 + A1 B0 in span(Q0, Q1).
  Every positive answer is verified by expanding (a l + A)(a m + B) = a T in the algebra.
s(T) <= 2 witness: lambda(T) <= 2, or a linear form l with s(T mod l) <= 1 (then T = l C + T', and the
  two products (a l) C and the product for T' satisfy the definition); verified by expansion.
"""
import itertools, sys

def mul(P, Q):
    R = set()
    for p in P:
        for q in Q:
            if p & q == 0:
                R ^= {p | q}
    return R

def subst(T, img, n):
    """img[i] = set of monomials replacing x_i."""
    R = set()
    for mono in T:
        P = {0}
        for i in range(n):
            if mono >> i & 1:
                P = mul(P, img[i])
        R ^= P
    return R

def lin(mask, n):
    return {1 << i for i in range(n) if mask >> i & 1}

def subspaces2(n):
    """all 2-dimensional subspaces of F_2^n as reduced echelon pairs (l, m, i, j):
    pivots = lowest set bits i < j, l has no x_j, m has no x_i."""
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            free_l = [r for r in range(i + 1, n) if r != j]
            free_m = [r for r in range(j + 1, n)]
            for cl in range(1 << len(free_l)):
                l = 1 << i
                for t, r in enumerate(free_l):
                    if cl >> t & 1: l |= 1 << r
                for cm in range(1 << len(free_m)):
                    m = 1 << j
                    for t, r in enumerate(free_m):
                        if cm >> t & 1: m |= 1 << r
                    out.append((l, m, i, j))
    return out

def reduce_mod_form(T, l, n):
    """T mod (l): substitute pivot variable; returns (restriction, pivot i)."""
    i = (l & -l).bit_length() - 1
    img = [{1 << k} for k in range(n)]
    img[i] = lin(l & ~(1 << i), n)
    return subst(T, img, n), i

def lam1(T, n):
    for l in range(1, 1 << n):
        if not reduce_mod_form(T, l, n)[0]:
            return l
    return None

def check_decomp(T, prods, n):
    """prods: list of (l, m, A, B) with l, m sets of degree-1 monomials; verify a T = sum (a l + A)(a m + B)."""
    a = 1 << n
    tot = set()
    for (l, m, A, B) in prods:
        P1 = {a | x for x in l} ^ set(A)
        P2 = {a | x for x in m} ^ set(B)
        tot ^= mul(P1, P2)
    return tot == {a | x for x in T}

def s_le_1(T, n, SUB2):
    """returns a verified decomposition (l, m, A, B) or None. T != 0."""
    l = lam1(T, n)
    if l is not None:
        # T = l * C: C = T with x_i removed after substitution x_i -> l
        i = (l & -l).bit_length() - 1
        img = [{1 << k} for k in range(n)]
        img[i] = lin(l, n) ^ set() # new coordinate Y = l sits on bit i: x_i = Y + rest
        img[i] = {1 << i} ^ lin(l & ~(1 << i), n)
        Tn = subst(T, img, n)           # in coordinates (Y on bit i)
        assert all(mo >> i & 1 for mo in Tn)
        C = {mo & ~(1 << i) for mo in Tn}  # T = Y * C in new coordinates; C has no x_i, so C is the same in old ones
        d = (lin(l, n), set(), set(), C)
        assert check_decomp(T, [d], n)
        return d
    others_cache = {}
    for (l, m, i, j) in SUB2:
        img = [{1 << k} for k in range(n)]
        img[i] = {1 << i} ^ lin(l & ~(1 << i), n)
        img[j] = {1 << j} ^ lin(m & ~(1 << j), n)
        Tn = subst(T, img, n)
        bi, bj = 1 << i, 1 << j
        if any(not (mo & (bi | bj)) for mo in Tn):
            continue                       # K is not a killer
        L = {mo & ~(bi | bj) for mo in Tn if mo & bi and mo & bj}
        Q0 = {mo & ~bi for mo in Tn if mo & bi and not mo & bj}
        Q1 = {mo & ~bj for mo in Tn if mo & bj and not mo & bi}
        if mul(Q0, Q1):
            continue
        oth = [k for k in range(n) if k not in (i, j)]
        forms = []
        for c in range(1 << len(oth)):
            forms.append(frozenset(1 << oth[t] for t in range(len(oth)) if c >> t & 1))
        S = [(u, v) for u in forms for v in forms if not (mul(u, Q0) ^ mul(v, Q1))]
        Lf = frozenset(L)
        byB = {}
        for (u, v) in S:
            byB.setdefault(v, []).append(u)
        span = [set(), set(Q0), set(Q1), set(Q0) ^ set(Q1)]
        coef = [(0, 0), (1, 0), (0, 1), (1, 1)]
        for (A0, B0) in S:
            B1 = frozenset(set(A0) ^ set(Lf))
            for A1 in byB.get(B1, []):
                W = mul(A0, B1) ^ mul(A1, B0)
                for sp, (al, be) in zip(span, coef):
                    if W == sp:
                        # back to old coordinates: Y0 = l, Y1 = m as forms in x
                        lf, mf = lin(l, n), lin(m, n)
                        A = mul(lf, A0) ^ mul(mf, A1) ^ set(Q1)
                        B = mul(lf, B0) ^ mul(mf, B1) ^ set(Q0)
                        if al: A ^= mul(lf, mf)
                        if be: B ^= mul(lf, mf)
                        d = (lf, mf, A, B)
                        assert check_decomp(T, [d], n), "reduction wrong"
                        return d
    return None

def lam_le_2(T, n, SUB2):
    if lam1(T, n) is not None: return 1
    for (l, m, i, j) in SUB2:
        R, _ = reduce_mod_form(T, l, n)
        m2 = m
        R2, _ = reduce_mod_form(R, m2, n)
        if not R2: return 2
    return None

def cubic(trip):
    return {sum(1 << i for i in t) for t in trip}

def s_le_2_witness(T, n, SUB2):
    """a form l with s(T mod l) <= 1; returns verified two-product decomposition or None."""
    for l in range(1, 1 << n):
        Tp, i = reduce_mod_form(T, l, n)
        if not Tp:
            continue
        d = s_le_1(Tp, n, SUB2)
        if d is None:
            continue
        # T + Tp is divisible by l: T + Tp = l * C
        D = set(T) ^ Tp
        img = [{1 << k} for k in range(n)]
        img[i] = {1 << i} ^ lin(l & ~(1 << i), n)
        Dn = subst(D, img, n)
        assert all(mo >> i & 1 for mo in Dn)
        Cn = {mo & ~(1 << i) for mo in Dn}
        prods = [(lin(l, n), set(), set(), Cn), d]
        assert check_decomp(T, prods, n)
        return l, prods
    return None

def main():
    n = 7
    SUB2 = subspaces2(n)
    assert len(SUB2) == 2667
    # controls in 6 variables embedded in 7 (table of pass 1): A, B have s = 2; 0x428-orbit has s = 1, lambda = 2
    A6 = cubic([(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)])
    B6 = cubic([(0,4,5),(1,2,3)])
    C6 = cubic([(0,1,2),(0,3,4),(1,3,5)])  # candidate of the third rank-6 orbit, checked below
    print("controls: s<=1(A) =", s_le_1(A6, n, SUB2) is not None, " s<=1(B) =", s_le_1(B6, n, SUB2) is not None,
          " lambda<=2:", lam_le_2(A6, n, SUB2), lam_le_2(B6, n, SUB2))
    dC = s_le_1(C6, n, SUB2)
    print("control: 012+034+135: lambda1 =", lam1(C6, n), " s<=1 =", dC is not None)
    reps = [
     [(2,3,6)], [(0,1,2),(1,3,6)], [(0,1,6),(2,3,5)], [(0,1,6),(2,3,5),(4,5,6)], [(0,3,6),(1,3,4),(2,4,6)],
     [(0,3,4),(1,4,6),(2,4,5)], [(0,4,6),(1,2,6),(1,3,5),(2,3,4)], [(0,2,3),(1,2,4),(1,3,5),(3,4,6)],
     [(0,3,4),(0,5,6),(1,3,6),(1,4,5),(1,5,6)], [(0,2,4),(0,3,5),(1,2,3),(1,5,6),(3,4,6)],
     [(0,3,4),(0,3,5),(0,3,6),(0,4,6),(1,3,4),(1,5,6),(2,3,6)]]
    author = [1,1,2,2,1,1,2,2,2,2,2]
    ok = True
    for c, tr in enumerate(reps):
        T = cubic(tr)
        lam = lam_le_2(T, n, SUB2)
        d = s_le_1(T, n, SUB2)
        if d is not None:
            s = "1"
            how = "verified one-product decomposition"
        else:
            if lam == 2:
                s = "2"; how = "s > 1 (exhaustive), s <= lambda = 2"
            else:
                w = s_le_2_witness(T, n, SUB2)
                if w is None:
                    s = ">=2 (no witness of the form l C + (s <= 1) found)"; how = ""
                else:
                    s = "2"; how = "s > 1 (no killer of dimension <= 2), verified witness T = l C + T', l = %s" % bin(w[0])
        agree = s == str(author[c])
        ok &= agree
        print("class %2d  lambda<=2: %s  s = %s  [%s]  author %d  agree %s" % (c, lam, s, how, author[c], agree))
    print("all agree:", ok)

if __name__ == "__main__":
    main()
