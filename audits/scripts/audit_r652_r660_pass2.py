#!/usr/bin/env python3
"""Audit run 325, pass 2 of rows 26c-21r and 26c-21s (rounds 652 to 660 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md).
Standard library only.  python3 audit_r652_r660_pass2.py
"""
import itertools, math, random
random.seed(325)

# ---------- Test 1: Det-type bound of round 652: m_fg(W) = 2, m_fg(C_{2k+1}) >= k+1 ----------
def cycle_cells(colours):
    """cells of a cycle; colours[i] = coordinate shared by cells i and i+1 (cyclically); other values private"""
    n = len(colours); cells = [[None]*3 for _ in range(n)]; fresh = itertools.count()
    for i, f in enumerate(colours):
        v = next(fresh); cells[i][f] = v; cells[(i+1) % n][f] = v
    for c in cells:
        for f in range(3):
            if c[f] is None: c[f] = next(fresh)
    return [tuple(c) for c in cells]
def m_fg(cells, f, g):
    best = 0; n = len(cells)
    for mask in range(1 << n):
        S = [cells[i] for i in range(n) if mask >> i & 1]
        if len({c[f] for c in S}) == len(S) == len({c[g] for c in S}): best = max(best, len(S))
    return best
W = [(0,0,1),(0,1,0),(1,0,0)]
assert all(m_fg(W, f, g) == 2 for f, g in ((0,1),(0,2),(1,2)))
cnt = 0
for k in range(2, 6):
    n = 2*k + 1
    for trial in range(60):
        while True:
            col = [random.randrange(3) for _ in range(n)]
            if all(col[i] != col[(i+1) % n] for i in range(n)): break
        cells = cycle_cells(col)
        assert all(m_fg(cells, f, g) >= k + 1 for f, g in ((0,1),(0,2),(1,2))); cnt += 1
print("Test 1: m_fg(W) = 2 for the three pairs; m_fg >= k+1 on %d properly coloured odd cycles (k = 2..5)" % cnt)

# ---------- Test 2: R139, the entropy step ----------
def H(p): return -sum(x*math.log2(x) for x in p if x > 1e-300)
def marg(cells, p, f):
    d = {}
    for c, x in zip(cells, p): d[c[f]] = d.get(c[f], 0.0) + x
    return list(d.values())
def frank(rows):   # rank over Q with fractions
    from fractions import Fraction
    M = [[Fraction(x) for x in r] for r in rows]; rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
for k in range(1, 8):
    n = 2*k + 1
    col = [i % 2 for i in range(2*k)] + [2]        # edges 0..2k-1 alternate colours 0,1; edge (2k,0) has colour 2
    cells = cycle_cells(col)
    for f in (0, 1): assert len({c[f] for c in cells}) == k + 1
    # linear system 'both marginals uniform': unique solution?
    rows = []
    for f in (0, 1):
        for v in {c[f] for c in cells}: rows.append([1 if c[f] == v else 0 for c in cells])
    assert frank(rows) == n, "solution not unique"
    p = [1.0/(k+1) if i % 2 == 0 else 0.0 for i in range(n)]
    for f in (0, 1): assert abs(H(marg(cells, p, f)) - math.log2(k+1)) < 1e-12
    h3 = H(marg(cells, p, 2)); assert abs(h3 - (math.log2(k+1) - 2.0/(k+1))) < 1e-12
print("Test 2: colour counts (k,k,1), k = 1..7: k+1 values in the two alternating coordinates; 'both uniform' has the unique solution p_even = 1/(k+1); third entropy = log(k+1) - 2/(k+1)")

def maxmin(cells, iters=4000):
    """maximise the concave function min_f H(P_f): mirror ascent on a soft minimum whose sharpness grows"""
    n = len(cells); best = 0.0
    p = [1.0/n]*n
    for it in range(iters):
        beta = 5.0 + it/10.0
        ms = []
        for f in range(3):
            d = {}
            for c, x in zip(cells, p): d[c[f]] = d.get(c[f], 0.0) + x
            ms.append(d)
        hs = [H(list(d.values())) for d in ms]; best = max(best, min(hs))
        m = min(hs); wts = [math.exp(-beta*(h - m)) for h in hs]; sw = sum(wts); wts = [x/sw for x in wts]
        g = [sum(wts[f]*(-math.log2(max(ms[f][c[f]], 1e-300))) for f in range(3)) for c in cells]
        lr = 2.0/(1 + it/50.0)
        q = [x*math.exp(lr*a) for x, a in zip(p, g)]; sq = sum(q); p = [max(x/sq, 1e-300) for x in q]
    return 2**best
quoted = {1: 1.890, 2: 2.982, 3: 3.995, 4: 4.998}
for k in range(1, 5):
    v = maxmin(cycle_cells([i % 2 for i in range(2*k)] + [2]))
    assert v < k + 1 and abs(v - quoted[k]) < 0.004, (k, v)
    print("   k = %d: 2^(max_P min_f H) = %.3f (lower estimate by mirror ascent; text: %.3f; k + 1 = %d)" % (k, v, quoted[k], k+1))
v = maxmin(cycle_cells([0,1,0,1,2,1,2]));  print("   C7 colour counts (2,3,2): %.3f (text: 4.000)" % v); assert abs(v - 4.0) < 0.004
v = maxmin(cycle_cells([0,1,2]*3)); print("   C9 colour counts (3,3,3): %.3f (text: 5.670)" % v); assert abs(v - 5.670) < 0.006
WW = W + [(a+2, b+2, c+2) for a, b, c in W]
v = maxmin(WW); print("   W (+) W: %.3f (text: 3.78; additivity of the support functionals gives 2 * 2^h(1/3) = %.4f)" % (v, 2*2**H([1/3, 2/3]))); assert abs(v - 2*2**H([1/3, 2/3])) < 0.004

# ---------- Test 3: pencil reformulation against the naive definition, F_2 ----------
def outer3(a, b, c, r):   # tensor as bitmask over r^3 cells
    m = 0
    for i in range(r):
        if a >> i & 1:
            for j in range(r):
                if b >> j & 1:
                    for l in range(r):
                        if c >> l & 1: m |= 1 << ((i*r + j)*r + l)
    return m
def stars(r):
    V = range(1 << r); o = {}
    S = set()
    pair = [[outer3(1, b, c, r) for c in V] for b in V]    # b (x) c placed in a-slot 0
    def lift(a, bc):  # a (x) (matrix bc given in a-slot 0)
        m = 0
        for i in range(r):
            if a >> i & 1: m |= bc << (i*r*r)
        return m
    mats = {}
    for up in V:
        for vp in V:
            for w in V:
                for wp in V:
                    mats[(pair[up][w] ^ pair[vp][wp], pair[up][wp])] = 1
    for X, Y in mats:
        for u in V:
            for v in V: S.add(lift(u, X) ^ lift(v, Y))
    return S
def unit(r): return sum(1 << ((i*r + i)*r + i) for i in range(r))
S2 = stars(2); assert any((unit(2) ^ s) in S2 for s in S2) and unit(2) not in S2
S3 = stars(3); n3 = sum(1 for s in S3 if (unit(3) ^ s) in S3)
assert n3 == 0 and unit(3) not in S3
print("Test 3: naive enumeration over F_2: %d star tensors in 2x2x2 (<2> is a sum of two, not one), %d in 3x3x3; <3> = S1 + S2 has %d solutions (pencil program: 0)" % (len(S2), len(S3), n3))

# ---------- Test 4: R142 induction step from the statement, random stars over F_p ----------
def run_step(p, r, trials):
    done = 0
    inv = lambda x: pow(x, p - 2, p)
    for _ in range(trials):
        u, up, vp, v, w, wp = ([random.randrange(p) for _ in range(r)] for _ in range(6))
        def S(i, j, l): return (u[i]*up[j]*w[l] + u[i]*vp[j]*wp[l] + v[i]*up[j]*wp[l]) % p
        if S(0, 0, 0) == 0: continue
        nz = [u[0] != 0, up[0] != 0, wp[0] != 0]; assert sum(nz) >= 2
        # functionals: kill[f] = vector to be killed in factor f (or None: plain projection)
        if nz[0] and nz[1]: kill = [u, up, None]
        elif nz[0] and nz[2]: kill = [u, None, wp]
        else: kill = [None, up, wp]
        def F(f):   # (r-1) x r matrix
            M = []
            for l in range(1, r):
                row = [0]*r; row[l] = 1
                if kill[f] is not None: row[0] = (-kill[f][l]*inv(kill[f][0])) % p
                M.append(row)
            return M
        A, B, C = F(0), F(1), F(2)
        ap = lambda M, x: [sum(a*b for a, b in zip(row, x)) % p for row in M]
        # image of the star is zero
        uu, vv, uup, vvp, ww, wwp = ap(A, u), ap(A, v), ap(B, up), ap(B, vp), ap(C, w), ap(C, wp)
        for i in range(r-1):
            for j in range(r-1):
                for l in range(r-1):
                    assert (uu[i]*uup[j]*ww[l] + uu[i]*vvp[j]*wwp[l] + vv[i]*uup[j]*wwp[l]) % p == 0
                    t = sum(A[i][e]*B[j][e]*C[l][e] for e in range(r)) % p
                    assert t == (1 if i == j == l else 0)
        done += 1
    return done
tot = sum(run_step(p, r, 400) for p in (2, 3, 5, 7) for r in (2, 3, 4))
print("Test 4: R142 step on %d random stars with S(1,1,1) != 0 (F_2, F_3, F_5, F_7; r = 2, 3, 4): star killed, <r> -> <r-1>" % tot)

# ---------- Test 5: F058 (round 657): symmetric slices vanishing on Z x Z, n = 4, d = 2, Q = 3 over F_2 ----------
def rank2(rows, ncol):
    rows = list(rows); rk = 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i] >> c & 1), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i] >> c & 1: rows[i] ^= rows[rk]
        rk += 1
    return rk
hyper = []   # bases of the 15 hyperplanes of F_2^4
for f in range(1, 16):
    vs = [x for x in range(1, 16) if bin(x & f).count("1") % 2 == 0]
    b = [vs[0]]
    for x in vs:
        if rank2(b + [x], 4) > len(b): b.append(x)
    hyper.append(b)
def bil(x, M, y): return sum(1 for i in range(4) for j in range(4) if x >> i & 1 and y >> j & 1 and M[i][j]) % 2
def q3(Ms):
    for Ub in hyper:
        for Vb in hyper:
            N = [sum(bil(Ub[i], M, Vb[j]) << (3*i + j) for i in range(3) for j in range(3)) for M in Ms]
            if rank2(N, 9) < 3: continue
            span = [a for a in (N[0]*c0 ^ N[1]*c1 ^ N[2]*c2 for c0 in (0, 1) for c1 in (0, 1) for c2 in (0, 1)) if a]
            r1 = []
            for a in span:
                rows = [(a >> (3*i)) & 7 for i in range(3)]
                if rank2(rows, 3) == 1:
                    col = next(x for x in rows if x); rowv = sum(1 << i for i in range(3) if rows[i])
                    r1.append((rowv, col))
            for t in itertools.combinations(r1, 3):
                if rank2([x[0] for x in t], 3) == 3 and rank2([x[1] for x in t], 3) == 3: return (Ub, Vb)
    return None
free = [(0,0),(0,1),(1,1),(0,2),(0,3),(1,2),(1,3)]     # entries outside Z x Z, Z = span(e_2, e_3)
viol = 0; first = None; T5 = 300
for _ in range(T5):
    Ms = []
    for s in range(3):
        M = [[0]*4 for _ in range(4)]
        for (i, j) in free:
            if random.getrandbits(1): M[i][j] = M[j][i] = 1
        Ms.append(M)
    wit = q3(Ms)
    if wit:
        viol += 1
        if first is None: first = (Ms, wit)
assert viol > 0
print("Test 5: F058: %d of %d random triples of symmetric 4x4 slices vanishing on Z x Z (dim Z = 2) have Q = 3 > n - d = 2; first: slices %s on hyperplanes with bases %s" % (viol, T5, first[0], first[1]))
print("ALL TESTS PASSED")
