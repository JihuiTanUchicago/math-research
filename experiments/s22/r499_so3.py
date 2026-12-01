"""Round 499: second-order test for rank-3 slots (0, m1, l2, m2): pairs (A1)(a m1 + B1), (a l2 + A2)(a m2 + B2).
Coordinates z0 = m1, z1 = l2, z2 = m2 (basis of K'), complement w. Q_0 = A1, Q_1 = B2, Q_2 = A2 (the quadric multiplying z_j in (L)),
Q_j = C_j + sum_l z_l n_jl + (K'-quadratic); B1 = b0 + sum_l z_l beta_l + ... free.
 (S) K'-deg 0:  C0 b0 + C1 C2 = 0                       (FO3; affine space of b0)
 (L) K'-deg 2:  n_jl + n_lj = coefficient of z_j z_l w in T
 (S) K'-deg 1:  for each l: C0 beta_l + n_0l b0 + C2 n_1l + C1 n_2l = 0
For each b0 in the FO3 solution space the last two are linear in (n, beta). Excluded iff no b0 admits a solution."""
import itertools
import r488
from r488 import rref, to_y, coords
def prod(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if not a & b: out ^= {a | b}
    return out
def solve_affine(rows):            # rows: (mask, rhs); returns (particular, kernel basis) or None
    piv = {}
    for mask, rhs in rows:
        while mask:
            p = mask.bit_length() - 1
            if p in piv: pm, pr = piv[p]; mask ^= pm; rhs ^= pr
            else: piv[p] = (mask, rhs); break
        if not mask and rhs: return None
    return piv
def so3_passes(S, slots, cap=4096):
    _, m1, l2, m2 = slots
    N = r488.N
    Sy = to_y(S, coords([m1, l2, m2]))
    mc = N - 3
    C = [set(), set(), set()]; T2 = set()
    for m in Sy:
        k = m & 7; nk = bin(k).count('1')
        if nk == 1: C[k.bit_length() - 1].add(m >> 3)
        elif nk == 2: T2.add(m)
    quads = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(mc), 2)]
    # FO3: C0 * b0 = C1 C2, b0 in span(quads)
    target = prod(C[1], C[2])
    idx = {}
    def vec(P):
        v = 0
        for m in P: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        return v
    gens = [vec(prod(C[0], {q})) for q in quads]; tv = vec(target)
    # solve sum c_q gens_q = tv : unknown bits c (len(quads)); equations per monomial
    nm = len(idx)
    rows = [(sum(((gens[q] >> e) & 1) << q for q in range(len(quads))), (tv >> e) & 1) for e in range(nm)]
    piv = solve_affine(rows)
    if piv is None: return False
    # enumerate solutions: free variables = non-pivots
    pivots = set(piv); free = [q for q in range(len(quads)) if q not in pivots]
    if len(free) > cap.bit_length() + 1 and 2 ** len(free) > cap: return None    # undecided (too many b0)
    order = sorted(piv)                       # back-substitution from low pivot upward
    def solution(fbits):
        x = 0
        for i, q in enumerate(free):
            if fbits >> i & 1: x |= 1 << q
        for p in order:
            mask, rhs = piv[p]; r = rhs
            rest = mask & ~(1 << p)
            r ^= bin(rest & x).count('1') & 1
            if r: x |= 1 << p
        return x
    nvar_n = 9 * mc
    var_n = lambda j, l, w: (j * 3 + l) * mc + w
    var_b = lambda l, w: nvar_n + l * mc + w
    L2 = []
    for j, l in itertools.combinations(range(3), 2):
        for w in range(mc):
            L2.append(((1 << var_n(j, l, w)) | (1 << var_n(l, j, w)), 1 if ((1 << j) | (1 << l) | (1 << (3 + w))) in T2 else 0))
    for fb in range(2 ** len(free)):
        x = solution(fb)
        b0 = {quads[q] for q in range(len(quads)) if x >> q & 1}
        rows = list(L2)
        for l in range(3):
            coeff = {}
            def add(P, var):           # P quadric set times linear unknown var(w) -> cubic monomials
                for q in P:
                    for w in range(mc):
                        if not q >> w & 1:
                            mono = q | (1 << w); coeff[mono] = coeff.get(mono, 0) ^ (1 << var(w))
            add(C[0], lambda w: var_b(l, w)); add(b0, lambda w: var_n(0, l, w))
            add(C[2], lambda w: var_n(1, l, w)); add(C[1], lambda w: var_n(2, l, w))
            rows += [(mask, 0) for mask in coeff.values()]
        if solve_affine(rows) is not None: return True
    return False
