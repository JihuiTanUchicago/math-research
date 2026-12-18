"""Auditor library (run 269): squarefree algebra over F2, own change of variables, first order (Lemma 3.2)
and second order (Lemma 3.4) of proofs/DIRECT_SUM_2C5.md implemented from the statements. No author code."""
import itertools
def mulp(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if not a & b: R ^= {a | b}
    return R
def gf2_inverse(rows, n):
    # rows[i] = bitmask of row i; returns inverse rows
    A = [rows[i] | (1 << (n + i)) for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i] >> c & 1)
        A[c], A[p] = A[p], A[c]
        for i in range(n):
            if i != c and A[i] >> c & 1: A[i] ^= A[c]
    return [a >> n for a in A]
def rank(vs):
    piv = {}; r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r
def T_C5(shift=0):
    return {(1 << i | 1 << (5 + i) | 1 << (5 + (i + 1) % 5)) << shift for i in range(5)}
def adapt(T, forms, n):
    """New coordinates in which forms[j] is variable j; the other new variables are original variables.
    Returns T in the new coordinates and the list of original variables kept."""
    r = len(forms); basis = list(forms); kept = []
    for v in range(n):
        if rank(basis + [1 << v]) > len(basis): basis.append(1 << v); kept.append(v)
    assert len(basis) == n
    # new variable w_i = basis[i] (a form in the old variables): row i of M. old = M^-1 new.
    # old variable x_q = sum_i Minv[q][i] w_i  where (w) = M (x) as column vectors
    M = [0] * n                                        # M[i] bit q: coefficient of x_q in w_i
    for i in range(n): M[i] = basis[i]
    Minv = gf2_inverse(M, n)                           # x_q = sum_i (Minv[q] bit i) w_i
    for q in range(n):                                 # check
        s = 0
        for i in range(n):
            if Minv[q] >> i & 1: s ^= M[i]
        assert s == 1 << q
    img = [{1 << i for i in range(n) if Minv[q] >> i & 1} for q in range(n)]
    out = set()
    for mono in T:
        P = {0}
        for q in range(n):
            if mono >> q & 1: P = mulp(P, img[q])
        out ^= P
    return out, kept
def graded(T, r):
    """T in adapted coordinates (variables 0..r-1 = K). Returns C_j (sets), tau[(k,l)] (sets, k<l)."""
    KM = (1 << r) - 1
    assert all(m & KM for m in T), "K is not a killer"
    C = [{m ^ (1 << j) for m in T if m & KM == 1 << j} for j in range(r)]
    tau = {(k, l): {m ^ (1 << k) ^ (1 << l) for m in T if m & KM == (1 << k | 1 << l)} for k in range(r) for l in range(k + 1, r)}
    return C, tau
class Space:
    """monomial index for polynomials in the free variables"""
    def __init__(self, free):
        self.free = free; self.idx = {}
    def vec(self, P):
        v = 0
        for m in P:
            if m not in self.idx: self.idx[m] = len(self.idx)
            v |= 1 << self.idx[m]
        return v
def kernel(vecs):
    """kernel of the map e_i -> vecs[i]: list of bitmasks over i"""
    piv = {}; ker = []
    for i, v in enumerate(vecs):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker
def alt_rank(B, r):
    return rank([B[i] for i in range(r)])
def in_span(vecs, target):
    piv = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    v = target
    while v:
        h = v.bit_length() - 1
        if h in piv: v ^= piv[h]
        else: return False
    return True
def second_order_r8(C, tau, B, free, W=220, pre=None):
    """Lemma 3.4: is there a symmetric matrix s of linear forms in the free variables with
    sum_k q_kl D_k = 0 for every l, q_kl = tau_kl [k<l] + s_kl, D_k = sum_j B_jk C_j.  B: list of row bitmasks."""
    r = 8
    D = []
    for k in range(r):
        d = set()
        for j in range(r):
            if B[j] >> k & 1: d ^= C[j]
        D.append(d)
    sp = Space(free)
    vD = [[sp.vec(mulp({1 << v}, D[k])) for v in free] for k in range(r)]
    blk = lambda l, x: x << (W * l)
    cols = []
    for k in range(r):
        for l in range(k, r):
            for a in range(len(free)):
                v = blk(l, vD[k][a])
                if k != l: v ^= blk(k, vD[l][a])
                cols.append(v)
    rhs = 0
    for l in range(r):
        e = set()
        for k in range(l): e ^= mulp(tau[(k, l)], D[k])
        rhs ^= blk(l, sp.vec(e))
    assert len(sp.idx) <= W
    return in_span(cols, rhs)
