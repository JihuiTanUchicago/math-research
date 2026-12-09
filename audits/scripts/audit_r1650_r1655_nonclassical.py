#!/usr/bin/env python3
"""Audit run 136: MILESTONE_B_FILTERS Sections 515 to 520 (R691 to R696). Independent exact checks.
Phase F = e(P/8), P = 4 C + 2 Q + L (integers), x in {0,1}^N as bitmask.
Usage: python3 audits/scripts/audit_r1650_r1655_nonclassical.py   (about 30 s)"""
import random, itertools, math, cmath
random.seed(136)
pc = lambda v: bin(v).count("1")

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r

class Phase:
    """C: set of 3-subsets (tuples a<b<c); Q: dict (e,f), e<f -> int; Ql: list of ints (linear part of Q); L: list of ints"""
    def __init__(s, N, C, Q, Ql, L): s.N, s.C, s.Q, s.Ql, s.L = N, C, Q, Ql, L
    def P(s, x):
        v = 0
        for (a, b, c) in s.C:
            if x >> a & x >> b & x >> c & 1: v += 4
        for (e, f), a in s.Q.items():
            if x >> e & x >> f & 1: v += 2 * a
        for e in range(s.N):
            if x >> e & 1: v += 2 * s.Ql[e] + s.L[e]
        return v % 8
    def T(s, h, g, k):
        b = lambda v, i: v >> i & 1
        t = 0
        for tri in s.C:
            for (a, bb, c) in itertools.permutations(tri):
                t ^= b(h, a) & b(g, bb) & b(k, c)
        for (e, f), a in s.Q.items():
            if a & 1:
                for (u, w) in ((e, f), (f, e)):
                    t ^= (b(h, u) & b(g, u) & b(k, w)) ^ (b(h, u) & b(k, u) & b(g, w)) ^ (b(g, u) & b(k, u) & b(h, w))
        for e in range(s.N):
            if s.L[e] & 1: t ^= b(h, e) & b(g, e) & b(k, e)
        return t
    def plant(s, K):
        """fix x_e = 1 for e in K; return phase on the same index set with K coordinates dead"""
        C = set(); Q = {}; Ql = [0] * s.N; L = [0] * s.N
        for tri in s.C:
            fr = [a for a in tri if a not in K]
            if len(fr) == 3: C.add(tri)
            elif len(fr) == 2: Q[tuple(fr)] = Q.get(tuple(fr), 0) + 2
            elif len(fr) == 1: L[fr[0]] += 4
        for (e, f), a in s.Q.items():
            fr = [u for u in (e, f) if u not in K]
            if len(fr) == 2: Q[(e, f)] = Q.get((e, f), 0) + a
            elif len(fr) == 1: L[fr[0]] += 2 * a
        for e in range(s.N):
            if e not in K: L[e] += 2 * s.Ql[e] + s.L[e]
        return Phase(s.N, C, Q, [0] * s.N, L)

def rand_phase(N, dens=0.5):
    C = {t for t in itertools.combinations(range(N), 3) if random.random() < dens}
    Q = {p: random.randrange(4) for p in itertools.combinations(range(N), 2)}
    return Phase(N, C, Q, [random.randrange(4) for _ in range(N)], [random.randrange(8) for _ in range(N)])

# ---------- A. R693 (i): third derivative, all x, h, g, k ----------
bad = cases = nz = 0
for N, reps in ((3, 40), (4, 6)):
    for _ in range(reps):
        F = rand_phase(N); Pv = [F.P(x) for x in range(1 << N)]
        for h in range(1 << N):
            for g in range(1 << N):
                for k in range(1 << N):
                    t = 4 * F.T(h, g, k); nz += t > 0
                    for x in range(1 << N):
                        d = (Pv[x ^ h ^ g ^ k] - Pv[x ^ h ^ g] - Pv[x ^ h ^ k] - Pv[x ^ g ^ k] + Pv[x ^ h] + Pv[x ^ g] + Pv[x ^ k] - Pv[x]) % 8
                        cases += 1; bad += d != t
print("A  R693 (i) third derivative = 4 T_F mod 8: cases", cases, "nonzero T", nz, "failures", bad)

# ---------- B. R693 (ii): planting restricts T_F ----------
bad = cases = nz = 0
for _ in range(60):
    N = 5; F = rand_phase(N); K = set(random.sample(range(N), random.choice((1, 2))))
    G = F.plant(K); free = [e for e in range(N) if e not in K]; Km = sum(1 << e for e in K)
    # G really is F with x_K = 1 (up to a constant)
    c0 = (F.P(Km) - G.P(0)) % 8
    for x in range(1 << N):
        if x & Km == 0:
            cases += 1; bad += (F.P(x | Km) - G.P(x) - c0) % 8 != 0
    for h in range(1 << N):
        if h & Km: continue
        for g in range(1 << N):
            if g & Km: continue
            for k in range(1 << N):
                if k & Km: continue
                cases += 1; t = F.T(h, g, k); nz += t; bad += t != G.T(h, g, k)
print("B  R693 (ii) planting = coordinate restriction of T_F: cases", cases, "nonzero T", nz, "failures", bad)

# ---------- C. R691 (ii), (iii), R692 (i) on graphs ----------
def adj_rows(N, edges):
    A = [0] * N
    for e, f in edges: A[e] |= 1 << f; A[f] |= 1 << e
    return A
def mulA(A, v):
    return sum((pc(A[e] & v) & 1) << e for e in range(len(A)))
def Lh_rows(A, h):
    N = len(A); Ah = mulA(A, h); rows = []
    for e in range(N):
        r = 0
        for f in range(N):
            if f != e and (A[e] >> f & 1) and ((h >> e ^ h >> f) & 1): r |= 1 << f
        if Ah >> e & 1: r |= 1 << e
        rows.append(r)
    return rows, Ah
def bias_direct(A):
    """P_(h,g)( A(h*g) + h*(Ag) + g*(Ah) = 0 )"""
    N = len(A); tab = [mulA(A, v) for v in range(1 << N)]; z = 0
    for h in range(1 << N):
        for g in range(1 << N):
            z += (tab[h & g] ^ (h & tab[g]) ^ (g & tab[h])) == 0
    return z / 4 ** N
c0 = math.log2(2 / (1 + 2 ** -0.5))
graphs = []
for N in (4, 5, 6, 7):
    for p in (0.2, 0.5, 0.8):
        for _ in range(3):
            graphs.append((N, [e for e in itertools.combinations(range(N), 2) if random.random() < p]))
named = {}
for a in (1, 2, 3, 4): named["K_%d,%d" % (a, a)] = (2 * a, [(i, a + j) for i in range(a) for j in range(a)])
for N in (4, 6, 8): named["clique%d" % N] = (N, list(itertools.combinations(range(N), 2)))
for N in (4, 6, 8): named["matching%d" % N] = (N, [(2 * i, 2 * i + 1) for i in range(N // 2)])
for N in (4, 6, 8): named["path%d" % N] = (N, [(i, i + 1) for i in range(N - 1)])
f1 = f2 = f3 = f4 = f5 = 0; tot = 0; minratio = 9; hs = 0
for name, (N, E) in list(named.items()) + [("rnd", g) for g in graphs]:
    A = adj_rows(N, E); rA = rank(A)
    if rA == 0: continue
    tot += 1; s = 0.0
    for h in range(1 << N):
        rows, Ah = Lh_rows(A, h); r = rank(rows); s += 2.0 ** -r; hs += 1
        f1 += 2 * r < pc(Ah)                                  # R692 (i) rank L_h >= wt(Ah)/2
    b = s / 2 ** N
    if N <= 7 or name.startswith("K_"):
        f2 += abs(b - bias_direct(A)) > 1e-12                 # R690 (i) both formulas agree
    ar = -math.log2(b)
    f3 += ar > 3 * rA + 1e-9                                  # R691 (ii)
    f4 += ar < c0 * rA - 1e-9                                 # R692 (i)
    minratio = min(minratio, ar / rA)
    if N <= 7:                                                # R691 (iii) all disjoint U, W
        best = 0
        for lab in itertools.product((0, 1, 2), repeat=N):
            U = sum(1 << e for e in range(N) if lab[e] == 1)
            W = [e for e in range(N) if lab[e] == 2]
            best = max(best, rank([A[w] & U for w in W]))
        f5 += ar < math.log2(4 / 3) * best - 1e-9
    if name != "rnd": print("   %-10s N=%d rankA=%d arank=%.3f ratio=%.3f" % (name, N, rA, ar, ar / rA))
print("C  graphs", tot, "h tested", hs, "| rank L_h < wt(Ah)/2:", f1, "| formula mismatch:", f2,
      "| arank > 3 rank A:", f3, "| arank < 0.2284 rank A:", f4, "| sub-box failures:", f5, "| min arank/rankA %.3f" % minratio)

# ---------- D. R691 (iv): Q = sum U_i V_i + 2B + L mod 4 from a symplectic decomposition of A ----------
def alt_decomp(A, N):
    """A alternating (bitmask rows): return pairs (u, v) with A = sum u v^T + v u^T"""
    A = A[:]; out = []
    while any(A):
        e = next(i for i in range(N) if A[i]); f = (A[e] & -A[e]).bit_length() - 1
        u, v = A[e], A[f]                     # rows e, f ; A_ef = 1
        # A' = A + u v^T + v u^T  (kills rows e, f)
        for i in range(N):
            if u >> i & 1: A[i] ^= v
            if v >> i & 1: A[i] ^= u
        out.append((u, v))
    return out
bad = cases = 0
for _ in range(200):
    N = random.choice((4, 5, 6)); E = {p: random.randrange(4) for p in itertools.combinations(range(N), 2)}
    lin = [random.randrange(4) for _ in range(N)]
    A = adj_rows(N, [p for p, a in E.items() if a & 1]); prs = alt_decomp(A, N)
    assert 2 * len(prs) == rank(A)
    # residual coefficients: Q - sum U_i V_i must have even off-diagonal coefficients
    res = dict(E); resl = lin[:]
    for (u, v) in prs:
        for e in range(N):
            for f in range(N):
                if (u >> e & 1) and (v >> f & 1):
                    if e == f: resl[e] -= 1
                    else: res[(min(e, f), max(e, f))] -= 1
    cases += 1; bad += any(a % 2 for a in res.values())
    for x in range(1 << N):                   # pointwise identity mod 4
        q = sum(a for (e, f), a in E.items() if x >> e & x >> f & 1) + sum(lin[e] for e in range(N) if x >> e & 1)
        r = sum(pc(u & x) * pc(v & x) for u, v in prs) + sum(a for (e, f), a in res.items() if x >> e & x >> f & 1) \
            + sum(resl[e] for e in range(N) if x >> e & 1)
        bad += (q - r) % 4 != 0
print("D  R691 (iv) decomposition with rank(A)/2 products, residual 2B + L: cases", cases, "failures", bad)

# ---------- E. R692 (ii) / R690 (iv): degree-2 phases e(L/4 + B/2), exhaustive N = 3, 4 ----------
def wht(v):
    v = v[:]; n = len(v); h = 1
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                a, b = v[j], v[j + h]; v[j], v[j + h] = a + b, a - b
        h *= 2
    return v
bad1 = bad2 = cases = 0; hist = {}
for N in (3, 4):
    pairs = list(itertools.combinations(range(N), 2))
    for c in itertools.product(range(4), repeat=N):
        for bm in range(1 << len(pairs)):
            M = [0] * N
            for i, (e, f) in enumerate(pairs):
                if bm >> i & 1: M[e] |= 1 << f; M[f] |= 1 << e
            for e in range(N):
                if c[e] & 1: M[e] |= 1 << e
            s = rank(M)
            vals = []
            for x in range(1 << N):
                q = sum(c[e] for e in range(N) if x >> e & 1) + 2 * sum(1 for i, (e, f) in enumerate(pairs) if bm >> i & 1 and x >> e & x >> f & 1)
                vals.append(1j ** (q % 4))
            W = wht(vals); supp = [t for t in range(1 << N) if abs(W[t]) > 1e-9]
            # f = function of d parities times a character  <=>  affine span of the Walsh support has dim d
            d = rank([t ^ supp[0] for t in supp])
            cases += 1
            bad1 += d > s                                   # function of <= s parities, times one character: s + 1 forms
            bad2 += abs(W[0] / 2 ** N) ** 2 > 2.0 ** -s + 1e-12
            hist[(N, s)] = max(hist.get((N, s), 0), d)
print("E  degree-2 phases, all (L mod 4, B) for N = 3, 4: cases", cases, "| Walsh support affine dim > rank M:", bad1,
      "| abs(E f)^2 > 2^-rank M:", bad2, "| max affine dim by (N, rank M):", sorted(hist.items()))

# ---------- F. R696: realization, exhaustive N = 3, sampled N = 4; rank-one pieces ----------
def tensor(F):
    N = F.N; return tuple(F.T(1 << a, 1 << b, 1 << c) for a in range(N) for b in range(N) for c in range(N))
def balanced_sym(t, N):
    T = lambda a, b, c: t[(a * N + b) * N + c]
    for a in range(N):
        for b in range(N):
            for c in range(N):
                if len({T(*p) for p in itertools.permutations((a, b, c))}) > 1: return False
            if T(a, a, b) != T(b, b, a): return False
    return True
N = 3; tris = list(itertools.combinations(range(N), 3)); prs = list(itertools.combinations(range(N), 2))
seen = set(); bad = 0
for cb in range(1 << len(tris)):
    for qb in range(1 << len(prs)):
        for lb in range(1 << N):
            F = Phase(N, {t for i, t in enumerate(tris) if cb >> i & 1}, {p: qb >> i & 1 for i, p in enumerate(prs)}, [0] * N, [lb >> e & 1 for e in range(N)])
            t = tensor(F); bad += not balanced_sym(t, N); seen.add(t)
# count balanced symmetric forms on N = 3 directly: symmetric forms = values on 10 multisets
ms = list(itertools.combinations_with_replacement(range(N), 3)); cnt = 0
for bits in range(1 << len(ms)):
    val = {m: bits >> i & 1 for i, m in enumerate(ms)}
    ok = all(val[tuple(sorted((a, a, b)))] == val[tuple(sorted((b, b, a)))] for a in range(N) for b in range(N) if a != b)
    cnt += ok
print("F1 R696 (i), N = 3: phases modulo degree-2 phases", 1 << (len(tris) + len(prs) + N), "distinct T_F", len(seen),
      "unbalanced T_F", bad, "| balanced symmetric forms (direct count)", cnt)
bad = unb = cases = 0
for N in (3, 4, 5):
    for _ in range(700):
        l = random.randrange(1, 1 << N); B = [0] * N
        for e in range(N):
            for f in range(e, N):
                if random.random() < 0.5: B[e] |= 1 << f; B[f] |= 1 << e
        Bf = lambda u, v: sum(pc(B[e] & v) for e in range(N) if u >> e & 1) & 1
        T = lambda a, b, c: (pc(l & a) & Bf(b, c) ^ pc(l & b) & Bf(a, c) ^ pc(l & c) & Bf(a, b)) & 1
        bal = all(T(1 << e, 1 << e, 1 << f) == T(1 << f, 1 << f, 1 << e) for e in range(N) for f in range(N))
        crit = all(((l >> f & 1) & (B[e] >> e & 1)) == ((l >> e & 1) & (B[f] >> f & 1)) for e in range(N) for f in range(N))
        cases += 1; bad += bal != crit; unb += not bal
print("F2 R696 (ii) criterion l_f B_ee = l_e B_ff: cases", cases, "mismatches", bad, "unbalanced", unb)

# ---------- G. R694 row 1: (paths of length 2)/4 + weight/8 on the 10 edges of K_5 ----------
ed = list(itertools.combinations(range(5), 2)); N = 10
A = adj_rows(N, [(i, j) for i in range(N) for j in range(i + 1, N) if set(ed[i]) & set(ed[j])])
tab = [mulA(A, v) for v in range(1 << N)]; z = 0
for h in range(1 << N):
    th = tab[h]
    for g in range(1 << N):
        hg = h & g
        z += (tab[hg] ^ (h & tab[g]) ^ (g & th) ^ hg) == 0     # T_Q + T_L (c = all ones)
print("G  arank(T_F) for paths2/4 + weight/8 at K_5: %.2f (author: 7.58)" % -math.log2(z / 4 ** N))
