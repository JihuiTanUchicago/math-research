"""Round 511: second-order test SO5 for rank-5 slots (l1 = 0): symplectic coordinates z0 = m1, (z1, z2), (z3, z4) a symplectic basis of P for pi.
Q_0 = A1, Q_1 = B2, Q_2 = A2, Q_3 = B3, Q_4 = A3 (quadric multiplying z_j in (L)); (S) = Q0 B1 + Q1 Q2 + Q3 Q4.
 deg 0: C0 b0 + C1C2 + C3C4 = 0 (affine space of b0)
 (L) deg 2: n_jl + n_lj = coeff of z_j z_l w in T
 deg 1, each l: C0 beta_l + n_0l b0 + C1 n_2l + C2 n_1l + C3 n_4l + C4 n_3l = 0
For each b0 linear in (n, beta); excluded iff no b0 works. Returns True (passes), False (excluded), None (b0 space over cap)."""
import itertools
import r488
from r488 import rref, to_y, coords, symplectic_basis, xorsum
from r499_so3 import prod, solve_affine
def so5_passes(S, m1, P, bits, cap=4096):
    N = r488.N
    g = symplectic_basis(bits, 4)
    F = [xorsum(P[i] for i in range(4) if c >> i & 1) for c in g]
    Sy = to_y(S, coords([m1] + F)); d = 5; mc = N - d
    C = [set() for _ in range(d)]; T2 = set()
    for m in Sy:
        k = m & 31; nk = bin(k).count('1')
        if nk == 1: C[k.bit_length() - 1].add(m >> d)
        elif nk == 2: T2.add(m)
    quads = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(mc), 2)]
    target = prod(C[1], C[2]) ^ prod(C[3], C[4])
    idx = {}
    def vec(Pq):
        v = 0
        for m in Pq: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        return v
    gens = [vec(prod(C[0], {q})) for q in quads]; tv = vec(target); nm = len(idx)
    rows = [(sum(((gens[q] >> e) & 1) << q for q in range(len(quads))), (tv >> e) & 1) for e in range(nm)]
    piv = solve_affine(rows)
    if piv is None: return False
    free = [q for q in range(len(quads)) if q not in piv]
    if 2 ** len(free) > cap: return None
    order = sorted(piv)
    def solution(fb):
        x = 0
        for i, q in enumerate(free):
            if fb >> i & 1: x |= 1 << q
        for p in order:
            mask, rhs = piv[p]; r = rhs ^ (bin(mask & ~(1 << p) & x).count('1') & 1)
            if r: x |= 1 << p
        return x
    vn = lambda j, l, w: (j * d + l) * mc + w
    vb = lambda l, w: d * d * mc + l * mc + w
    L2 = []
    for j, l in itertools.combinations(range(d), 2):
        for w in range(mc):
            L2.append(((1 << vn(j, l, w)) | (1 << vn(l, j, w)), 1 if ((1 << j) | (1 << l) | (1 << (d + w))) in T2 else 0))
    for fb in range(2 ** len(free)):
        x = solution(fb); b0 = {quads[q] for q in range(len(quads)) if x >> q & 1}
        rows2 = list(L2)
        for l in range(d):
            coeff = {}
            def add(Pq, var):
                for q in Pq:
                    for w in range(mc):
                        if not q >> w & 1:
                            mono = q | (1 << w); coeff[mono] = coeff.get(mono, 0) ^ (1 << var(w))
            add(C[0], lambda w: vb(l, w)); add(b0, lambda w: vn(0, l, w))
            add(C[1], lambda w: vn(2, l, w)); add(C[2], lambda w: vn(1, l, w))
            add(C[3], lambda w: vn(4, l, w)); add(C[4], lambda w: vn(3, l, w))
            rows2 += [(m, 0) for m in coeff.values()]
        if solve_affine(rows2) is not None: return True
    return False
