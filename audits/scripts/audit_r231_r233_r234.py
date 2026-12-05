#!/usr/bin/env python3
"""Second AI audit of proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md (R231, R232 encoding, R233)
and proofs/PARAMETERIZED_SUBRANK_CLAUDE.md (R234).  Standard library only.
Usage: python3 audit_r231_r233_r234.py [char|hyper|r231|r232|r233|r234|all]   (all: about three minutes)
Independent of experiments/s25, s26 (not read)."""
import sys, random, itertools, cmath, math
from fractions import Fraction as Fr
random.seed(20261205)

# ---------- exact linear algebra over Q ----------
def rank_q(rows):
    m = [[Fr(x) for x in r] for r in rows]
    rk = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(m)) if m[i][c] != 0), None)
        if p is None: continue
        m[rk], m[p] = m[p], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk
def det_q(m):
    n = len(m)
    if n == 0: return Fr(1)
    m = [[Fr(x) for x in r] for r in m]; d = Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: m[c], m[p] = m[p], m[c]; d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return d
def psd(G):
    n = len(G)
    for r in range(1, n + 1):
        for S in itertools.combinations(range(n), r):
            if det_q([[G[i][j] for j in S] for i in S]) < 0: return False
    return True
def semidefinite(G): return psd(G) or psd([[-x for x in r] for r in G])

def tval(T, x, y):
    n3 = len(T[0][0])
    return [sum(x[i] * y[j] * T[i][j][k] for i in range(len(x)) for j in range(len(y)) if x[i] and y[j]) for k in range(n3)]
def witness2(T, x1, x2, y1, y2):
    """diagonal vectors independent modulo the off-diagonal span (k = 2), exact"""
    W = [tval(T, x1, y2), tval(T, x2, y1)]
    D = [tval(T, x1, y1), tval(T, x2, y2)]
    return rank_q(W + D) - rank_q(W) == 2
def canon_vectors(n, vals=(-1, 0, 1)):
    out = []
    for v in itertools.product(vals, repeat=n):
        nz = [a for a in v if a]
        if nz and nz[0] > 0: out.append(v)
    return out
def small_witness(T, vals=(-1, 0, 1)):
    n1, n2 = len(T), len(T[0])
    X, Y = canon_vectors(n1, vals), canon_vectors(n2, vals)
    for a in range(len(X)):
        for b in range(a + 1, len(X)):
            for y1 in Y:
                for y2 in Y:
                    if y1 != y2 and witness2(T, X[a], X[b], y1, y2): return (X[a], X[b], y1, y2)
    return None

# ---------- R231 criterion ----------
def minor_forms(T):
    n1, n2, n3 = len(T), len(T[0]), len(T[0][0])
    forms = []
    for i, i2 in itertools.combinations(range(n1), 2):
        for j, j2 in itertools.combinations(range(n2), 2):
            G = [[Fr(0)] * n3 for _ in range(n3)]
            for k in range(n3):
                for l in range(n3):
                    c = T[i][j][k] * T[i2][j2][l] - T[i][j2][k] * T[i2][j][l]
                    G[k][l] += Fr(c, 2); G[l][k] += Fr(c, 2)
            forms.append(G)
    return forms
def criterion231(T):
    forms = minor_forms(T)
    if not forms: return False, 0
    flat = [[x for r in G for x in r] for G in forms]
    d = rank_q(flat)
    if d >= 2: return True, d
    if d == 0: return False, 0
    G = next(G for G in forms if any(x != 0 for r in G for x in r))
    return (not semidefinite(G)), 1
def hyperdet(S):
    a = lambda i, j, k: S[i][j][k]
    # discriminant of det(s S_1 + t S_2), slices in the third index
    A = a(0,0,0)*a(1,1,0) - a(0,1,0)*a(1,0,0)
    C = a(0,0,1)*a(1,1,1) - a(0,1,1)*a(1,0,1)
    B = a(0,0,0)*a(1,1,1) + a(0,0,1)*a(1,1,0) - a(0,1,0)*a(1,0,1) - a(0,1,1)*a(1,0,0)
    return B * B - 4 * A * C, (A, B, C)
def restrict(T, A, B, C):
    return [[[sum(A[p][i] * B[q][j] * C[r][k] * T[i][j][k] for i in range(len(T)) for j in range(len(T[0])) for k in range(len(T[0][0])))
              for r in range(len(C))] for q in range(len(B))] for p in range(len(A))]
def form_AB(T, a1, a2, b1, b2):
    """symmetric matrix of f_{A,B}(c) = det(A M(c) B^T), computed directly (not through the minors)"""
    n3 = len(T[0][0])
    p = [[tval(T, a, b) for b in (b1, b2)] for a in (a1, a2)]
    G = [[Fr(0)] * n3 for _ in range(n3)]
    for k in range(n3):
        for l in range(n3):
            c = p[0][0][k] * p[1][1][l] - p[0][1][k] * p[1][0][l]
            G[k][l] += Fr(c, 2); G[l][k] += Fr(c, 2)
    return G
def delta_certificate(T, vals=(-1, 0, 1)):
    """the proof's own 'if' direction: small A, B with f_{A,B} indefinite, then C with Delta((A x B x C) T) > 0"""
    n1, n2, n3 = len(T), len(T[0]), len(T[0][0])
    X, Y, Z = canon_vectors(n1, vals), canon_vectors(n2, vals), canon_vectors(n3, vals)
    for a1, a2 in itertools.combinations(X, 2):
        for b1, b2 in itertools.combinations(Y, 2):
            G = form_AB(T, a1, a2, b1, b2)
            if all(x == 0 for r in G for x in r) or semidefinite(G): continue
            val = lambda z: sum(G[k][l] * z[k] * z[l] for k in range(n3) for l in range(n3))
            for c1, c2 in itertools.combinations(Z, 2):
                if val(c1) * val(c2) < 0:
                    assert hyperdet(restrict(T, [a1, a2], [b1, b2], [c1, c2]))[0] > 0
                    return True
            for c1, c2 in itertools.combinations(Z, 2):      # indefinite but no sign change on small vectors
                if hyperdet(restrict(T, [a1, a2], [b1, b2], [c1, c2]))[0] > 0: return True
    return False
def rand_tensor(n1, n2, n3, dens, vals=(-1, 1)):
    return [[[random.choice(vals) if random.random() < dens else 0 for _ in range(n3)] for _ in range(n2)] for _ in range(n1)]
def rand_gl(n, big=2):
    while True:
        g = [[random.randint(-big, big) for _ in range(n)] for _ in range(n)]
        if det_q(g) != 0: return g
def embed(S, n1, n2, n3):
    T = [[[0] * n3 for _ in range(n2)] for _ in range(n1)]
    for i in range(len(S)):
        for j in range(len(S[0])):
            for k in range(len(S[0][0])): T[i][j][k] = S[i][j][k]
    return restrict(T, rand_gl(n1), rand_gl(n2), rand_gl(n3))

def test_char():
    """witness characterisation against the definition (A x B x C) T = <2>, over F_2, complete over A, B, C"""
    def run(n1, n2, n3, count):
        bad = yes = 0
        rowsA = list(itertools.product(range(2), repeat=n1)); rowsB = list(itertools.product(range(2), repeat=n2))
        rowsC = list(itertools.product(range(2), repeat=n3))
        for _ in range(count):
            T = [[[random.randint(0, 1) for _ in range(n3)] for _ in range(n2)] for _ in range(n1)]
            direct = wit = False
            for x1 in rowsA:
                for x2 in rowsA:
                    for y1 in rowsB:
                        for y2 in rowsB:
                            v = {(p, q): [sum(x[i] * y[j] * T[i][j][k] for i in range(n1) for j in range(n2)) % 2 for k in range(n3)]
                                 for p, x in enumerate((x1, x2)) for q, y in enumerate((y1, y2))}
                            m = lambda u: sum(b << k for k, b in enumerate(u))
                            v11, v12, v21, v22 = m(v[0, 0]), m(v[0, 1]), m(v[1, 0]), m(v[1, 1])
                            Wsp = {0, v12, v21, v12 ^ v21}
                            w = v11 not in Wsp and v22 not in Wsp and (v11 ^ v22) not in Wsp
                            d = False
                            for c1 in rowsC:
                                m1 = m(c1); dot = lambda u: bin(u & m1).count('1') & 1
                                if not (dot(v11) == 1 and dot(v12) == 0 and dot(v21) == 0 and dot(v22) == 0): continue
                                for c2 in rowsC:
                                    m2 = m(c2); dot2 = lambda u: bin(u & m2).count('1') & 1
                                    if dot2(v11) == 0 and dot2(v12) == 0 and dot2(v21) == 0 and dot2(v22) == 1: d = True; break
                                if d: break
                            if w != d: bad += 1
                            wit |= w; direct |= d
            yes += direct
        print(f"char F2 {n1}x{n2}x{n3}: {count} tensors, all (x1,x2,y1,y2): pointwise mismatches {bad}; Q>=2 for {yes}")
        return bad
    assert run(2, 2, 3, 60) == 0 and run(2, 3, 4, 12) == 0

def test_hyper():
    """(a): 2x2x2 integer tensors.  Delta a positive square -> explicit rational witness from the two roots;
    Delta <= 0 -> no witness with entries in {-2..2}; Delta transforms by (det g1 det g2 det g3)^2."""
    npos = nneg = nsq = 0
    for trial in range(1500):
        S = [[[random.randint(-2, 2) for _ in range(2)] for _ in range(2)] for _ in range(2)]
        D, (A, B, C) = hyperdet(S)
        g = [rand_gl(2) for _ in range(3)]
        D2 = hyperdet(restrict(S, *g))[0]
        assert D2 == D * (det_q(g[0]) * det_q(g[1]) * det_q(g[2])) ** 2
        if D > 0:
            npos += 1
            r = math.isqrt(D)
            if r * r == D:
                nsq += 1
                # roots of A s^2 + B s t + C t^2 in P^1(Q)
                if A != 0: roots = [(Fr(-B + r, 2 * A), Fr(1)), (Fr(-B - r, 2 * A), Fr(1))]
                else: roots = [(Fr(1), Fr(0)), (Fr(-C), Fr(B))]
                sl = []
                for (s, t) in roots:
                    R = [[s * S[i][j][0] + t * S[i][j][1] for j in range(2)] for i in range(2)]
                    assert rank_q(R) == 1, (S, roots)
                    sl.append(R)
                # left / right kernels give x_i, y_j:  x_2 kills column space of R_1 etc.
                def lker(R):  # x with x R = 0
                    for x in ((1, 0), (0, 1), (1, 1), (1, -1)):
                        pass
                    a, b = R[0], R[1]
                    c = 0 if (a[0] != 0 or b[0] != 0) else 1
                    return (b[c], -a[c])
                def rker(R):
                    Rt = [[R[0][0], R[1][0]], [R[0][1], R[1][1]]]
                    return lker(Rt)
                x2, x1 = lker(sl[0]), lker(sl[1]); y2, y1 = rker(sl[0]), rker(sl[1])
                assert witness2(S, x1, x2, y1, y2), (S, x1, x2, y1, y2)
        else:
            nneg += 1
            if trial % 3 == 0:
                assert small_witness(S, (-2, -1, 0, 1, 2)) is None, S
    print(f"hyper: 1500 tensors; Delta > 0: {npos} (square: {nsq}, explicit witness verified for each); Delta <= 0: {nneg}, "
          f"no witness in {{-2..2}} for every third; transformation law exact on all")

def test_r231():
    fam = []
    for _ in range(70): fam.append(("sparse", rand_tensor(*random.choice([(2, 2, 2), (2, 3, 3), (3, 3, 3), (3, 3, 2), (2, 3, 4), (3, 3, 4)]), random.choice([0.3, 0.45, 0.6]))))
    Cx = [[[1, 0], [0, 1]], [[0, 1], [-1, 0]]]          # C as an R-algebra
    for _ in range(12): fam.append(("C/R", embed(Cx, *random.choice([(2, 2, 2), (3, 3, 3), (2, 3, 4), (3, 2, 3)]))))
    Wt = [[[0, 1], [1, 0]], [[1, 0], [0, 0]]]
    for _ in range(8): fam.append(("W", embed(Wt, *random.choice([(2, 2, 2), (3, 3, 3)]))))
    for _ in range(6):                                   # rank-one flattening
        n = (3, 3, 3); a = [random.randint(-1, 1) for _ in range(3)]
        M = [[random.randint(-1, 1) for _ in range(3)] for _ in range(3)]
        fam.append(("flat", [[[a[i] * M[j][k] for k in range(3)] for j in range(3)] for i in range(3)]))
    # dim L = 1 with a semidefinite generator of rank 3: one 2x2 block of slices spanning a definite form
    for _ in range(8):
        S = [[[1, 0, 0], [0, 1, 1]], [[0, -1, 1], [1, 0, 0]]]   # det M(c) = c0^2 + c1^2 - c2^2 ... indefinite
        S2 = [[[1, 0, 0], [0, 1, 0]], [[0, -1, 0], [1, 0, 0]], ]  # padded C/R, third coordinate unused
        fam.append(("pad", embed(random.choice([S, S2]), 3, 3, 3)))
    stats = {}
    for name, T in fam:
        crit, d = criterion231(T)
        big = max(abs(x) for a in T for b in a for x in b) > 3
        if crit:
            w = small_witness(T) if not big else None
            ok = w is not None or delta_certificate(T)
            kind = "witness" if w is not None else "Delta>0 certificate"
            assert ok, ("criterion True but nothing found", T)
        else:
            assert small_witness(T) is None, ("criterion False but witness", T)
            assert not delta_certificate(T), ("criterion False but Delta > 0", T)
            kind = "no witness, no Delta>0 in {-1,0,1}"
        key = (name, crit, d, kind); stats[key] = stats.get(key, 0) + 1
    for k in sorted(stats, key=str): print("r231", k, stats[k])
    # semidefinite spaces: P = K u -K impossible; multilinear lemma on the criterion-False tensors is implied by dim L <= 1.

def test_r232():
    """the rank encoding of the corrected proof: witness iff for some r: all (r+1)-minors of the off-diagonal block vanish
    and some (r+k)-minor of the full matrix is nonzero.  Random integer matrices n3 x k^2, k = 2, 3."""
    def minors_all_zero(cols, r, n3):
        if r > min(len(cols), n3): return True
        for R in itertools.combinations(range(n3), r):
            for Cc in itertools.combinations(range(len(cols)), r):
                if det_q([[cols[c][i] for c in Cc] for i in R]) != 0: return False
        return True
    bad = tot = yes = 0
    for k, n3 in ((2, 3), (2, 4), (2, 5), (3, 5)):
        for _ in range(120 if k == 2 else 25):
            base = [[random.randint(-1, 1) for _ in range(n3)] for _ in range(random.randint(1, n3))]
            cols = [[sum(random.randint(-1, 1) * b[i] for b in base) for i in range(n3)] for _ in range(k * k)]
            diag = [cols[i * k + i] for i in range(k)]; off = [cols[i * k + j] for i in range(k) for j in range(k) if i != j]
            wit = rank_q(off + diag) - rank_q(off) == k
            enc = False
            for r in range(0, n3 - k + 1):
                if minors_all_zero(off, r + 1, n3) and not minors_all_zero(cols, r + k, n3): enc = True
            tot += 1; yes += wit; bad += (wit != enc)
    print(f"r232 encoding: {tot} matrices, witnesses {yes}, mismatches {bad}")
    assert bad == 0

def test_r233():
    """projection lemma over F_2, k = 2, m = 4: every witness of T is a witness of T[:, :, S] for some |S| = 4; and
    Q(T) >= 2 iff some T[:, :, S] has Q >= 2 (complete search over x1, x2, y1, y2)."""
    def run(n1, n2, n3, count, dens):
        subsets = [sum(1 << i for i in S) for S in itertools.combinations(range(n3), min(4, n3))]
        X = range(1, 1 << n1); Y = range(1, 1 << n2)
        nyes = nw = 0
        for _ in range(count):
            T = [[sum((random.random() < dens) << k for k in range(n3)) for _ in range(n2)] for _ in range(n1)]
            def val(x, y):
                v = 0
                for i in range(n1):
                    if x >> i & 1:
                        for j in range(n2):
                            if y >> j & 1: v ^= T[i][j]
                return v
            def ind(v11, v12, v21, v22):
                Wsp = (0, v12, v21, v12 ^ v21)
                return v11 not in Wsp and v22 not in Wsp and (v11 ^ v22) not in Wsp
            full = False; proj = [False] * len(subsets)
            for x1 in X:
                for x2 in X:
                    if x2 <= x1: continue
                    for y1 in Y:
                        for y2 in Y:
                            if y1 == y2: continue
                            v = (val(x1, y1), val(x1, y2), val(x2, y1), val(x2, y2))
                            w = ind(*v)
                            some = False
                            for t, s in enumerate(subsets):
                                if ind(*(u & s for u in v)):
                                    proj[t] = True; some = True
                                    assert w, "projection created a witness"
                            if w:
                                full = True; nw += 1
                                assert some, ("witness lost under every coordinate projection", T)
            assert full == any(proj)
            nyes += full
        print(f"r233 lemma F2 {n1}x{n2}x{n3}: {count} tensors, Q>=2 for {nyes}, {nw} witnesses each kept by some S, none created")
    run(3, 3, 5, 60, 0.3); run(3, 3, 6, 40, 0.25); run(2, 3, 6, 60, 0.4)
    run(3, 3, 5, 150, 0.08); run(3, 3, 6, 150, 0.06); run(2, 2, 6, 150, 0.15)
    # sharpness of m = k^2: a tensor with a witness spanning 4 third-factor directions needs |S| = 4?  (3 can suffice
    # after projection only if injectivity modulo W survives; record how often |S| = 3 already works)
    n1 = n2 = 2; n3 = 4
    T = [[1, 2], [4, 8]]   # T(e_i, e_j) = e_{2i+j}: all four values independent, Q = 2 over F_2
    subs3 = [sum(1 << i for i in S) for S in itertools.combinations(range(4), 3)]
    def val(x, y, T=T):
        v = 0
        for i in range(2):
            for j in range(2):
                if x >> i & 1 and y >> j & 1: v ^= T[i][j]
        return v
    ok3 = False
    for x1, x2, y1, y2 in itertools.product(range(1, 4), repeat=4):
        for s in subs3:
            v11, v12, v21, v22 = (val(x1, y1) & s, val(x1, y2) & s, val(x2, y1) & s, val(x2, y2) & s)
            Wsp = (0, v12, v21, v12 ^ v21)
            if v11 not in Wsp and v22 not in Wsp and (v11 ^ v22) not in Wsp: ok3 = True
    print("r233 remark: generic 2x2x4 tensor, some 3-coordinate projection keeps Q >= 2:", ok3, "(the bound k^2 is sufficient, not claimed sharp)")

def test_r234():
    # (i) character bound: |Pr_D[Mx = b] - q^-c| <= (1 - q^-c) eps for an arbitrary distribution D with max bias eps
    for q in (2, 3):
        worst = 0.0
        om = cmath.exp(2j * cmath.pi / q)
        for _ in range(60):
            m = random.randint(3, 5)
            pts = [tuple(random.randrange(q) for _ in range(m)) for _ in range(random.randint(20, 200))]
            eps = 0.0
            for a in itertools.product(range(q), repeat=m):
                if any(a):
                    s = sum(om ** (sum(x * y for x, y in zip(a, p)) % q) for p in pts) / len(pts)
                    eps = max(eps, abs(s))
            for _ in range(10):
                c = random.randint(1, m)
                while True:
                    M = [[random.randrange(q) for _ in range(m)] for _ in range(c)]
                    if rank_mod(M, q) == c: break
                x0 = [random.randrange(q) for _ in range(m)]
                b = [sum(r[i] * x0[i] for i in range(m)) % q for r in M]
                pr = sum(1 for p in pts if all(sum(r[i] * p[i] for i in range(m)) % q == bb for r, bb in zip(M, b))) / len(pts)
                slack = (1 - q ** -c) * eps - abs(pr - q ** -c)
                assert slack > -1e-9, (q, pr, c, eps)
                worst = max(worst, abs(pr - q ** -c) / ((1 - q ** -c) * eps))
        print(f"r234 bias bound over F_{q}: 600 systems, max ratio |Pr - q^-c| / ((1 - q^-c) eps) = {worst:.3f} (<= 1)")
    # (ii) per-step count over F_2, d = 3, k = 2: for a witness (A1*, A2*, A3*), the number of A1 with
    #      (A1 x A2* x A3*) T = <2> equals 2^(k n1 - k rank M1), M1 the n1 x k^2 flattening of (A2* x A3*) T
    for (n, cnt) in ((3, 40), (4, 12)):
        found = 0; minp = 1.0
        rows = list(itertools.product(range(2), repeat=n))
        while found < cnt:
            T = [[[int(random.random() < 0.4) for _ in range(n)] for _ in range(n)] for _ in range(n)]
            A = [[random.choice(rows) for _ in range(2)] for _ in range(3)]
            # plant: search random triples for a witness
            ok = False
            for _ in range(300):
                A = [[random.choice(rows) for _ in range(2)] for _ in range(3)]
                if is_unit2(T, A, n): ok = True; break
            if not ok: continue
            found += 1
            M1 = [[sum(A[1][p][j] * A[2][r][k] * T[i][j][k] for j in range(n) for k in range(n)) % 2 for p in range(2) for r in range(2)] for i in range(n)]
            rk = rank_mod(M1, 2)
            count = sum(1 for a1 in rows for a2 in rows if is_unit2(T, [[a1, a2], A[1], A[2]], n))
            assert count == 2 ** (2 * n - 2 * rk), (count, rk)
            assert 2 * rk <= 8
            minp = min(minp, count / 4 ** n)
        print(f"r234 step count F_2 n = {n}: {cnt} planted witnesses, #A1 = 2^(2n - 2 rank M1) on all; least probability {minp} (bound 2^-8 = {2**-8})")
    # (iii) the chain: given a witness, (A1, A2*, A3*) witness and then A2 random: every (A1, A2) reached this way is completable by A3
    n = 3; rows = list(itertools.product(range(2), repeat=n)); done = 0
    while done < 15:
        T = [[[int(random.random() < 0.4) for _ in range(n)] for _ in range(n)] for _ in range(n)]
        A = None
        for _ in range(300):
            B = [[random.choice(rows) for _ in range(2)] for _ in range(3)]
            if is_unit2(T, B, n): A = B; break
        if A is None: continue
        done += 1
        good1 = [(a1, a2) for a1 in rows for a2 in rows if is_unit2(T, [[a1, a2], A[1], A[2]], n)]
        A1 = list(random.choice(good1))
        good2 = [(b1, b2) for b1 in rows for b2 in rows if is_unit2(T, [A1, [b1, b2], A[2]], n)]
        assert good2 and len(good2) & (len(good2) - 1) == 0 and len(good2) * 2 ** 8 >= 4 ** n
        # final step by linear algebra agrees with search over A3
        for (b1, b2) in random.sample(good2, min(3, len(good2))):
            v = {(p, r): sum((sum(A1[p][i] * (b1, b2)[r][j] * T[i][j][k] for i in range(n) for j in range(n)) % 2) << k for k in range(n)) for p in range(2) for r in range(2)}
            Wsp = (0, v[0, 1], v[1, 0], v[0, 1] ^ v[1, 0])
            lin = v[0, 0] not in Wsp and v[1, 1] not in Wsp and (v[0, 0] ^ v[1, 1]) not in Wsp
            srch = any(is_unit2(T, [A1, [b1, b2], [c1, c2]], n) for c1 in rows for c2 in rows)
            assert lin and srch
    print("r234 chain: 15 instances, second step nonempty affine (power of 2, density >= 2^-8), last factor by linear algebra agrees with search")

def rank_mod(M, q):
    m = [list(r) for r in M]; rk = 0
    for c in range(len(m[0])):
        p = next((i for i in range(rk, len(m)) if m[i][c] % q), None)
        if p is None: continue
        m[rk], m[p] = m[p], m[rk]
        inv = pow(m[rk][c], -1, q)
        m[rk] = [x * inv % q for x in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][c] % q:
                f = m[i][c]; m[i] = [(a - f * b) % q for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk
def is_unit2(T, A, n):
    for p in range(2):
        for r in range(2):
            for s in range(2):
                v = 0
                for i in range(n):
                    if A[0][p][i]:
                        for j in range(n):
                            if A[1][r][j]:
                                for k in range(n):
                                    if A[2][s][k] and T[i][j][k]: v ^= 1
                if v != (1 if p == r == s else 0): return False
    return True

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    tests = dict(char=test_char, hyper=test_hyper, r231=test_r231, r232=test_r232, r233=test_r233, r234=test_r234)
    for name, f in tests.items():
        if mode in (name, "all"): f()
    print("done:", mode)
