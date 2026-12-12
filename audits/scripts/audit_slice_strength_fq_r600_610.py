#!/usr/bin/env python3
"""Second AI audit, run 167: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 717 to 789 (rounds 600 to 610).
Python 3 standard library only.  Run: python3 audits/scripts/audit_slice_strength_fq_r600_610.py
T1  R119 exhaustively on all 2x2x2x2 tensors over F_2, q = 2, every choice of free factor.
T2  F048 (mixed splits) and R119 exhaustively on all 2x2x2 tensors over F_2, q = 2.
T3  round 608 example: nu, m_f; the cancellation that invalidates the intermediate 'pinning' claim.
T4  R121 (b): nu(H x H') by branch and bound; truncated Fano: nu(H^2) = 4 > nu(H)^2; padding formula.
T5  R122: linear-algebra tightness test against brute-force injective labels on all supports in [2]^3.
"""
import itertools, random
from fractions import Fraction

# ---------- restrictions of tensors over F_2 with all sides 2 ----------
def tables(order):
    """tab[f][M][T] = image of T (bitmask over 2^order cells) under the 2x2 matrix M on factor f."""
    n = 1 << order
    tabs = []
    for f in range(order):
        sh = order - 1 - f
        row = []
        for M in range(16):
            m = [[(M >> 3) & 1, (M >> 2) & 1], [(M >> 1) & 1, M & 1]]  # m[new][old]
            img = []
            for cell in range(n):
                old = (cell >> sh) & 1
                v = 0
                for new in range(2):
                    if m[new][old]:
                        v ^= 1 << ((cell & ~(1 << sh)) | (new << sh))
                img.append(v)
            tab = [0] * (1 << n)
            for T in range(1, 1 << n):
                low = T & -T
                tab[T] = tab[T ^ low] ^ img[low.bit_length() - 1]
            row.append(tab)
        tabs.append(row)
    return tabs

def reach_unit(order):
    """set of T with Q_{F_2}(T) >= 2 (maps on distinct factors commute, so reachability = restriction)."""
    n = 1 << order
    unit = 1 | (1 << (n - 1))
    tabs = tables(order)
    R = bytearray(1 << n); R[unit] = 1
    changed = True
    while changed:
        changed = False
        for f in range(order):
            for M in range(16):
                tab = tabs[f][M]
                for T in range(1 << n):
                    if not R[T] and R[tab[T]]:
                        R[T] = 1; changed = True
    return R

def cells(T, order):
    return [tuple((c >> (order - 1 - f)) & 1 for f in range(order)) for c in range(1 << order) if (T >> c) & 1]

def m_free(supp, free, q):
    """are there q support elements pairwise distinct in every coordinate other than `free`?"""
    k = len(supp[0])
    for S in itertools.combinations(supp, q):
        if all(len({s[f] for s in S}) == q for f in range(k) if f != free):
            return True
    return False

def t1():
    R = reach_unit(4); cnt = 0; viol = 0; gapfree = 0
    for T in range(1, 1 << 16):
        if R[T]:
            cnt += 1
            s = cells(T, 4)
            if not all(m_free(s, f, 2) for f in range(4)): viol += 1
        else:
            s = cells(T, 4)
            if all(m_free(s, f, 2) for f in range(4)): gapfree += 1
    print("T1 2x2x2x2 over F_2: tensors with Q >= 2:", cnt, " violations of R119:", viol,
          " tensors with all m_f >= 2 but Q = 1:", gapfree)

def mixed_ok(supp, q):
    """B(T) >= q: for every split (class of i in {0,1,2}) there are support elements s_1..s_q with
    coordinate f pairwise distinct among the elements of classes != f."""
    for cls in itertools.product(range(3), repeat=q):
        ok = False
        for S in itertools.product(supp, repeat=q):
            good = True
            for f in range(3):
                vals = [S[i][f] for i in range(q) if cls[i] != f]
                if len(set(vals)) != len(vals): good = False; break
            if good: ok = True; break
        if not ok: return False
    return True

def t2():
    R = reach_unit(3); cnt = v1 = v2 = 0
    for T in range(1, 256):
        if R[T]:
            cnt += 1; s = cells(T, 3)
            if not all(m_free(s, f, 2) for f in range(3)): v1 += 1
            if not mixed_ok(s, 2): v2 += 1
    print("T2 2x2x2 over F_2: tensors with Q >= 2:", cnt, " violations of R119:", v1, " of F048:", v2)

# ---------- round 608 ----------
def t3():
    # cells (x, y, z) of the 8-edge example
    supp = [("0", "2", "p1"), ("1", "2", "p3"), ("1", "3", "p4"), ("0", "p2", "4"), ("1", "p5", "5"),
            ("p6", "2", "5"), ("p7", "3", "4"), ("p8", "3", "5")]
    G = [(0, 2), (1, 2), (1, 3), (0, 4), (1, 5), (2, 5), (3, 4), (3, 5)]
    nu = max(r for r in range(5) for S in itertools.combinations(G, r) if len({v for e in S for v in e}) == 2 * r)
    mf = []
    for free in range(3):
        best = 0
        for r in range(1, 9):
            if m_free(supp, free, r): best = r
        mf.append(best)
    print("T3 round 608 example: nu =", nu, " m_f (free = X, Y, Z) =", mf)
    # cancellation: image of the slice y2 = (A x0)(C z_p1)^T + (A x1)(C z_p3)^T + (A x_p6)(C z5)^T with
    # A x0 = e_i, C z5 = e_j, A x1 = e_j, C z_p3 = e_j, C z_p1 = e_i + e_j, A x_p6 = e_i (i = 0, j = 1), char 2
    def outer(u, v): return [[(a * b) % 2 for b in v] for a in u]
    def add(P, Q): return [[(a + b) % 2 for a, b in zip(r, s)] for r, s in zip(P, Q)]
    ei, ej = [1, 0, 0, 0], [0, 1, 0, 0]; eij = [1, 1, 0, 0]
    M = add(add(outer(ei, eij), outer(ej, ej)), outer(ei, ej))
    diag = all(M[r][c] == 0 for r in range(4) for c in range(4) if r != c)
    print("   image of y2 with C z_p1 = e_i + e_j, A x_p6 = e_i:", M, " diagonal:", diag,
          " (so 'C z_p1 in <e_i>, A x_p6 in <e_j>' is not forced; the support {i, j} is)")

# ---------- R121 (b) ----------
def nu_hyper(E):
    E = sorted(set(E), key=repr); best = [0]
    def rec(i, used, size):
        if size + (len(E) - i) <= best[0]: return
        if i == len(E):
            best[0] = max(best[0], size); return
        e = E[i]
        if all((f, v) not in used for f, v in enumerate(e)):
            rec(i + 1, used | {(f, v) for f, v in enumerate(e)}, size + 1)
        rec(i + 1, used, size)
    rec(0, frozenset(), 0)
    return best[0]

def kron(E, F):
    return [tuple((a, b) for a, b in zip(e, f)) for e in E for f in F]

def t4():
    fano = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    print("T4 truncated Fano: nu(H) =", nu_hyper(fano), " nu(H x H) =", nu_hyper(kron(fano, fano)))
    rng = random.Random(600); bad = 0; strict = 0; n_inst = 0
    for _ in range(40):
        E = list({tuple(rng.randrange(2) for _ in range(3)) for _ in range(rng.randint(2, 5))})
        for m in (1, 2):
            pad = E + [(("p", i),) * 3 for i in range(m)]
            lhs = nu_hyper(kron(pad, pad))
            n1, n2 = nu_hyper(E), nu_hyper(kron(E, E))
            if lhs != m * m + 2 * m * n1 + n2: bad += 1
            if n2 > n1 * n1: strict += 1
            n_inst += 1
    print("   padding formula nu((H + M_m)^2) = m^2 + 2 m nu(H) + nu(H^2):", n_inst, "instances, failures:", bad,
          "; nu(H^2) > nu(H)^2 in", strict)

# ---------- R122 ----------
def nullspace(rows, n):
    rows = [[Fraction(x) for x in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]; rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]; rows[i] = [a - fac * b for a, b in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    basis = []
    for c in range(n):
        if c in piv: continue
        v = [Fraction(0)] * n; v[c] = Fraction(1)
        for i, pc in enumerate(piv): v[pc] = -rows[i][c]
        basis.append(v)
    return basis

def tight_la(supp, sizes):
    off = [sum(sizes[:f]) for f in range(len(sizes))]; n = sum(sizes)
    rows = []
    for s in supp:
        r = [0] * n
        for f, a in enumerate(s): r[off[f] + a] = 1
        rows.append(r)
    B = nullspace(rows, n)
    for f, sz in enumerate(sizes):
        for a in range(sz):
            for b in range(a + 1, sz):
                if all(v[off[f] + a] == v[off[f] + b] for v in B): return False
    return True

def tight_brute(supp, sizes, rng_):
    labs = [list(itertools.permutations(range(-rng_, rng_ + 1), sz)) for sz in sizes]
    for u in itertools.product(*labs):
        if all(sum(u[f][a] for f, a in enumerate(s)) == 0 for s in supp): return True
    return False

def t5():
    allc = list(itertools.product(range(2), repeat=3)); mism = 0; ntight = 0
    for mask in range(1, 256):
        supp = [c for i, c in enumerate(allc) if (mask >> i) & 1]
        a = tight_la(supp, (2, 2, 2)); b = tight_brute(supp, (2, 2, 2), 3)
        ntight += a; mism += (a != b)
    print("T5 R122 on all 255 supports in [2]^3: tight:", ntight, " mismatches with brute force (labels in [-3,3]):", mism)

if __name__ == "__main__":
    t2(); t3(); t4(); t5(); t1()
