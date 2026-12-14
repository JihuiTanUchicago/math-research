#!/usr/bin/env python3
"""Audit run 235, pass 1 of
proofs/HARDNESS_MAGNIFICATION_DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE_CHATGPT.md (ChatGPT round 65).

Exterior algebra over F2 = squarefree commutative algebra; an element is a
Python set of bitmask monomials.  Standard library only.
Usage: python3 audit_divided_power_annihilator_pass1.py [--t3]
"""
import sys, random, itertools, time
from itertools import combinations, permutations

def mul(X, Y):
    out = set()
    for a in X:
        for b in Y:
            if a & b == 0:
                out ^= {a | b}
    return out

def add(X, Y):
    return X ^ Y

def gammas(H, jmax):
    """gamma_0..gamma_jmax of H via prod (1 + u m)."""
    G = [set() for _ in range(jmax + 1)]
    G[0] = {0}
    for m in H:
        for k in range(jmax, 0, -1):
            G[k] = G[k] ^ {m | a for a in G[k - 1] if a & m == 0}
    return G

def rank_and_kernel(cols):
    """cols: list of ints (bitsets over rows). Column elimination over F2.
    Returns rank, kernel basis (ints over column indices), pivot columns."""
    piv = {}            # lowbit -> (vec, comb)
    ker = []; pivcols = []
    for j, v in enumerate(cols):
        comb = 1 << j
        while v:
            lb = v & -v
            if lb in piv:
                pv, pc = piv[lb]
                v ^= pv; comb ^= pc
            else:
                piv[lb] = (v, comb); pivcols.append(j)
                break
        if v == 0:
            ker.append(comb)
    return len(piv), ker, pivcols

def to_int(S, rowidx):
    x = 0
    for m in S:
        x |= 1 << rowidx.setdefault(m, len(rowidx))
    return x

def pairs(n):
    return [(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n)]

def randE(n, rng, P):
    return {p for p in P if rng.random() < 0.5}

rng = random.Random(65)
ok = True
def check(name, cond, info=""):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + str(info) if info != "" else ""))

# ---------------------------------------------------------------- Section 2
# gamma_j(AB) = 0 for j >= 2, identity (1), gamma_j(Q) = 0 for j > t  (n = 8, random)
n = 8; P = pairs(n); bad = 0
for trial in range(300):
    A = randE(n, rng, P); B = randE(n, rng, P)
    G = gammas(mul(A, B), 2)
    if G[2]: bad += 1
check("S2 gamma_2(AB)=0, 300 random pairs, n=8", bad == 0)
n = 12; P = pairs(n); bad1 = bad2 = bad3 = 0
for trial in range(40):
    A1, B1, A2, B2 = (randE(n, rng, P) for _ in range(4))
    Q = add(mul(A1, B1), mul(A2, B2))
    G = gammas(Q, 3)
    prod = mul(mul(A1, B1), mul(A2, B2))
    if G[2] != prod: bad1 += 1
    if G[3]: bad2 += 1
    for C in (A1, B1, A2, B2, A1 ^ B2, A1 ^ B1 ^ A2 ^ B2):
        if mul(C, G[2]): bad3 += 1
check("S2 identity (1) for t=2, n=12, 40 random Q", bad1 == 0)
check("S2 gamma_3(Q)=0 for t=2", bad2 == 0)
check("S2 inclusion (2): U(T) annihilates gamma_t(Q)", bad3 == 0)

# ---------------------------------------------------------------- Lemma A
W = 6; A6 = {0b000011, 0b001100, 0b110000}
cols1 = []; ri = {}
for i in range(W):
    cols1.append(to_int(mul({1 << i}, A6), ri))
r1, k1, _ = rank_and_kernel(cols1)
P6 = pairs(W); ri = {}
cols2 = [to_int(mul({p}, A6), ri) for p in P6]
r2, k2, _ = rank_and_kernel(cols2)
kerset = {P6[j] for j in range(len(P6)) if k2[0] >> j & 1} if len(k2) == 1 else None
check("Lemma A: injective on Lambda^1 (rank 6)", r1 == 6, r1)
check("Lemma A: kernel on Lambda^2 is F2.A (rank 14, kernel = A)", r2 == 14 and kerset == A6, (r2, len(k2)))
# dimension 4 remark: A = p1q1+p2q2 on a 4-space, kernel on Lambda^2 has dim 5
A4 = {0b0011, 0b1100}; ri = {}
r4, k4, _ = rank_and_kernel([to_int(mul({p}, A4), ri) for p in pairs(4)])
check("Remark after Thm B: 4-dim block has kernel of dimension 5", len(k4) == 5, len(k4))

# ---------------------------------------------------------------- Theorem B and Section 8
def witness(t, n):
    r = 2 * t
    As = []
    for i in range(r):
        b = 6 * i
        As.append({(1 << b) | (1 << (b + 1)), (1 << (b + 2)) | (1 << (b + 3)), (1 << (b + 4)) | (1 << (b + 5))})
    Pm = {0}
    for A in As: Pm = mul(Pm, A)
    Q0 = set()
    for a in range(t): Q0 ^= mul(As[2 * a], As[2 * a + 1])
    return As, Pm, Q0

def Kcols(Pm, P):
    ri = {}
    cols = []
    for p in P:
        x = 0
        for m in Pm:
            if m & p == 0:
                x ^= 1 << ri.setdefault(m | p, len(ri))
        cols.append(x)
    return cols, ri

expected = {1: (12, 66, 234, 64, 2), 2: (24, 276, 9396, 272, 4), 3: (36, 630, 196830, 624, 6)}
ts = [1, 2] + ([3] if "--t3" in sys.argv else [])
for t in ts:
    n = 12 * t; r = 2 * t; P = pairs(n)
    As, Pm, Q0 = witness(t, n)
    t0 = time.time()
    G = gammas(Q0, t) if t <= 2 else None
    if G is not None:
        check("Thm B t=%d: gamma_t(Q_0) = prod A_i (3^r = %d monomials)" % (t, 3 ** r), G[t] == Pm and len(Pm) == 3 ** r)
    cols, ri = Kcols(Pm, P)
    nz_rows = len(ri)
    rk, ker, _ = rank_and_kernel(cols)
    kervecs = [{P[j] for j in range(len(P)) if k >> j & 1} for k in ker]
    # kernel = U_0 ?
    span_ok = len(ker) == r and all(any(True for _ in [0]) for _ in [0])
    def in_span(v):
        # U_0 has basis As with disjoint supports: v in span iff v is a union of whole A_i
        rest = set(v)
        for A in As:
            if A <= rest: rest -= A
        return not rest
    span_ok = len(ker) == r and all(in_span(v) for v in kervecs)
    check("Thm B / Sec 8 t=%d: (n,e,nonzero rows,rank,nullity) = %s" % (t, expected[t]),
          (n, len(P), nz_rows, rk, len(ker)) == expected[t], (n, len(P), nz_rows, rk, len(ker), "%.1fs" % (time.time() - t0)))
    check("Thm B t=%d: kernel equals U_0 (eq. (3))" % t, span_ok)
    # (4): products A_i A_j independent
    ri2 = {}
    c4 = [to_int(mul(As[i], As[j]), ri2) for i in range(r) for j in range(i + 1, r)]
    rk4, _, _ = rank_and_kernel(c4)
    check("Thm B t=%d: mu injective on Lambda^2 U_0 (eq. (4))" % t, rk4 == r * (r - 1) // 2, rk4)

# ---------------------------------------------------------------- Theorem C executed (t = 1, n = 12)
def transvect(X, i, j):
    """x_i -> x_i + x_j applied to an element."""
    out = set()
    for m in X:
        out ^= {m}
        if m >> i & 1 and not m >> j & 1:
            out ^= {(m ^ (1 << i)) | (1 << j)}
    return out

def solve_chart(t, n, moves_list, label):
    """Fixed chart (I, J, P-columns, Theta rows) chosen at Q_0; then run the construction of
    Section 4 at the points g.T_0 (g a product of transvections) and at given factor lists."""
    r = 2 * t; P = pairs(n); e = len(P); c = r * (r - 1) // 2
    As, Pm, Q0 = witness(t, n)
    cols, ri = Kcols(Pm, P)
    # choose J = pivot columns, I = pivot rows via elimination on columns
    piv = {}; J = []
    for j, v in enumerate(cols):
        while v:
            lb = v & -v
            if lb in piv: v ^= piv[lb]
            else:
                piv[lb] = v; J.append(j); break
    Pc = [j for j in range(e) if j not in set(J)]
    inv_ri = {i: m for m, i in ri.items()}
    Irows = [inv_ri[lb.bit_length() - 1] for lb in piv]      # row monomials (pivot rows)
    assert len(J) == e - r == len(Irows)
    def construct(Q, factors):
        """returns (Delta, Theta, recovered?)"""
        G = gammas(Q, t)[t]
        prod = {0}
        for F in factors: prod = mul(prod, F)
        assert G == prod                                     # identity (1) again
        rowpos = {m: k for k, m in enumerate(Irows)}
        # K_I(Q): columns restricted to rows I
        KI = []
        for p in P:
            x = 0
            for m in G:
                if m & p == 0 and (m | p) in rowpos: x ^= 1 << rowpos[m | p]
            KI.append(x)
        # Delta = det K_{I,J}; solve K_{I,J} y = K_{I,j} for j in Pc (Gaussian elimination over F2)
        basis = {}   # lowbit -> (vec, comb over J positions)
        for a, j in enumerate(J):
            v = KI[j]; comb = 1 << a
            while v:
                lb = v & -v
                if lb in basis:
                    v ^= basis[lb][0]; comb ^= basis[lb][1]
                else:
                    basis[lb] = (v, comb); break
            if v == 0: return 0, None, None
        Ns = []
        for j in Pc:
            v = KI[j]; comb = 0
            while v:
                lb = v & -v
                v ^= basis[lb][0]; comb ^= basis[lb][1]
            N = {P[j]} | {P[J[a]] for a in range(len(J)) if comb >> a & 1}
            Ns.append(N)
        # N_j in the FULL annihilator (not only the selected rows)?
        full = all(not mul(N, G) for N in Ns)
        return 1, Ns, full
    # Theta rows: fixed at Q_0
    d0, Ns0, full0 = construct(Q0, As)
    assert d0 == 1 and full0
    ri2 = {}
    Lc0 = [to_int(mul(Ns0[i], Ns0[j]), ri2) for i in range(r) for j in range(i + 1, r)]
    # pick c pivot rows of L(Q_0)
    piv = {}
    for v in Lc0:
        while v:
            lb = v & -v
            if lb in piv: v ^= piv[lb]
            else: piv[lb] = v; break
    inv2 = {i: m for m, i in ri2.items()}
    Trows = [inv2[lb.bit_length() - 1] for lb in piv]
    assert len(Trows) == c
    stats = dict(points=0, delta=0, theta=0, recovered=0, fullann=0)
    for factors in moves_list:
        Q = set()
        for a in range(t): Q ^= mul(factors[2 * a], factors[2 * a + 1])
        stats["points"] += 1
        d, Ns, full = construct(Q, factors)
        if not d: continue
        stats["delta"] += 1; stats["fullann"] += int(full)
        prods = [mul(Ns[i], Ns[j]) for i in range(r) for j in range(i + 1, r)]
        # c x c system on rows Trows
        M = [[int(m in pr) for pr in prods] + [int(m in Q)] for m in Trows]
        # Gaussian elimination
        rk = 0; piv_cols = []
        for col in range(c):
            pr = next((k for k in range(rk, c) if M[k][col]), None)
            if pr is None: break
            M[rk], M[pr] = M[pr], M[rk]
            for k in range(c):
                if k != rk and M[k][col]: M[k] = [x ^ y for x, y in zip(M[k], M[rk])]
            rk += 1
        if rk < c: continue
        stats["theta"] += 1
        h = [M[k][c] for k in range(c)]
        # R(Q) = sum h_ij N_i ^ N_j  as an alternating r x r matrix in the basis N;  compare with T:
        # (a) mu(R) = Q on ALL coordinates, (b) rank(R) = r,  (c) R = T as bivectors
        muR = set()
        for hh, pr in zip(h, prods):
            if hh: muR ^= pr
        # bivector as set of unordered pairs (frozenset of two E-coordinates) with F2 coefficients
        def wedge(X, Y):
            out = set()
            for a in X:
                for b in Y:
                    if a != b: out ^= {frozenset((a, b))}
            return out
        Rb = set(); idx = 0
        for i in range(r):
            for j in range(i + 1, r):
                if h[idx]: Rb ^= wedge(Ns[i], Ns[j])
                idx += 1
        Tb = set()
        for a in range(t): Tb ^= wedge(factors[2 * a], factors[2 * a + 1])
        if muR == Q and Rb == Tb: stats["recovered"] += 1
    print("     chart test %s: %s" % (label, stats))
    return stats

# t = 1: random dense factor pairs over F2 (generic F2 points), n = 12
n = 12; P = pairs(n)
pts = [[randE(n, rng, P), randE(n, rng, P)] for _ in range(1500)]
st = solve_chart(1, 12, pts, "t=1 n=12, 1500 random dense (A,B) over F2")
check("Thm C t=1: every point with Delta != 0 has N_j in the full annihilator", st["fullann"] == st["delta"])
check("Thm C t=1: every point with Delta.Theta != 0 is reconstructed exactly (mu(R)=Q, R=T)", st["recovered"] == st["theta"], st)
# intrinsic (chart-free) statistic: nullity of K(Q) at random dense F2 points, t = 1 (gamma_1(Q) = Q)
hist = {}
for A, B in pts[:300]:
    Q = mul(A, B)
    cols, _ = Kcols(Q, P)
    rk, ker, _ = rank_and_kernel(cols)
    hist[len(ker)] = hist.get(len(ker), 0) + 1
print("     nullity of K(AB) at 300 random dense F2 points (t=1, n=12; 2 means Ann_2 = U(T)):", dict(sorted(hist.items())))

# t = 1 and t = 2: points g.T_0, g = product of k random transvections
def moved_witness(t, n, k):
    As, _, _ = witness(t, n)
    F = [set(A) for A in As]
    for _ in range(k):
        i, j = rng.sample(range(n), 2)
        F = [transvect(A, i, j) for A in F]
    return F
for t, n, ks, cnt in ((1, 12, (1, 2, 4, 8), 40), (2, 24, (1, 2, 3), 6)):
    pts = [moved_witness(t, n, k) for k in ks for _ in range(cnt)]
    st = solve_chart(t, n, pts, "t=%d n=%d, g.T_0 with k in %s transvections" % (t, n, ks))
    check("Thm C t=%d (moved witness): N_j in the full annihilator when Delta != 0" % t, st["fullann"] == st["delta"])
    check("Thm C t=%d (moved witness): reconstruction exact when Delta.Theta != 0" % t, st["recovered"] == st["theta"] and st["theta"] > 0, st)

# ---------------------------------------------------------------- Theorem D: recursion H(R)
def Hrec(Qc, R, memo):
    if R == 0: return 1
    if R in memo: return memo[R]
    low = R & -R
    rest = [b for b in range(R.bit_length()) if (R >> b & 1) and (1 << b) != low]
    s = 0
    for tri in combinations(rest, 3):
        B = low | (1 << tri[0]) | (1 << tri[1]) | (1 << tri[2])
        if B in Qc: s ^= Hrec(Qc, R ^ B, memo)
    memo[R] = s
    return s
n = 12; P = pairs(n); bad = 0; tested = 0
for trial in range(6):
    A1, B1, A2, B2, A3, B3 = (randE(n, rng, P) for _ in range(6))
    Q = mul(A1, B1) ^ mul(A2, B2) ^ mul(A3, B3)
    G = gammas(Q, 3)
    memo = {}
    for S in combinations(range(n), 8):
        m = sum(1 << b for b in S); tested += 1
        if Hrec(Q, m, memo) != int(m in G[2]): bad += 1
    full = (1 << 12) - 1
    if Hrec(Q, full, memo) != int(full in G[3]): bad += 1
check("Thm D: recursion H(R) = coefficient of gamma_{|R|/4}(Q) (all 8-sets and the 12-set, n=12, 6 random Q)", bad == 0, tested)

# ---------------------------------------------------------------- Section 6: tripartite gadget
conds = 0; badc = 0; balanced = True
for h in range(1, 31):
    l = 3 * h
    d = lambda j: j % 3                          # colour of u_j, j = 1..l
    col = {}
    for j in range(1, l + 1):
        col[("u", j)] = d(j); col[("a", j)] = (d(j) + 1) % 3
        col[("b", j)] = (d(j) + 2) % 3; col[("c", j)] = (d(j) + 2) % 3
    triples = []
    for j in range(1, l + 1):
        triples.append((("u", j), ("a", j), ("b", j)))
        triples.append((("a", j), ("b", j % l + 1), ("c", j)))
    for k in range(1, h + 1):
        triples.append((("c", 3 * k - 2), ("c", 3 * k - 1), ("c", 3 * k)))
    for T3 in triples:
        conds += 1
        if sorted(col[v] for v in T3) != [0, 1, 2]: badc += 1
    if len(set(map(frozenset, triples))) != len(triples): badc += 1
    for kind in "uabc":
        cnt = [sum(1 for j in range(1, l + 1) if col[(kind, j)] == x) for x in range(3)]
        if cnt != [h, h, h]: balanced = False
    if h <= 3:
        # exact two modes: enumerate perfect matchings of the gadget where boundary vertices are optional
        verts = [v for v in col if v[0] != "u"]
        def count(used, covered_u, i, acc):
            # cover non-boundary vertices in fixed order
            nxt = next((v for v in verts if v not in used), None)
            if nxt is None:
                acc.append(frozenset(covered_u)); return
            for T3 in triples:
                if nxt in T3 and not any(v in used or v in covered_u for v in T3):
                    nu = set(used) | {v for v in T3 if v[0] != "u"}
                    ncu = set(covered_u) | {v for v in T3 if v[0] == "u"}
                    count(nu, ncu, i + 1, acc)
        acc = []; count(set(), set(), 0, acc)
        modes = sorted(len(x) for x in acc)
        if modes != [0, l]: badc += 1
check("Sec 6: every triple of the gadget is rainbow, simple hypergraph, sizes 1..30 (3255 conditions)", badc == 0 and conds == 3255, conds)
check("Sec 6: colour classes balanced within each gadget", balanced)

# ---------------------------------------------------------------- Theorem E
def Mm(w, m):
    s = 0
    for pi in permutations(range(m)):
        for sg in permutations(range(m)):
            v = 1
            for i in range(m):
                if not w[i][pi[i]][sg[i]]: v = 0; break
            s ^= v
    return s
bad = 0; tot = 0; ones = 0
for m in (2, 4):
    t = m // 2
    for trial in range(60 if m == 2 else 25):
        dens = 0.5 if m == 2 else 0.8
        w = [[[int(rng.random() < dens) for k in range(m)] for j in range(m)] for i in range(m)]
        C = [{(1 << j) | (1 << (m + k)) for j in range(m) for k in range(m) if w[i][j][k]} for i in range(m)]
        Q = set()
        for a in range(t): Q ^= mul(C[2 * a], C[2 * a + 1])
        core = (1 << (2 * m)) - 1
        # coefficient computed from the coefficients of Q alone (recursion of Thm D), and from the padded family
        co1 = Hrec(Q, core, {})
        # padded version: add private blocks of size 4 with a full-rank H_i (size is irrelevant to the coefficient)
        Bsz = 4; Cp = []
        for i in range(m):
            base = 2 * m + Bsz * i
            H = {(1 << (base + 2 * q)) | (1 << (base + 2 * q + 1)) for q in range(Bsz // 2)}
            Cp.append(C[i] ^ H)
        Qp = set()
        for a in range(t): Qp ^= mul(Cp[2 * a], Cp[2 * a + 1])
        co2 = Hrec(Qp, core, {})
        mm = Mm(w, m); tot += 1; ones += mm
        if not (co1 == mm == co2): bad += 1
check("Thm E: core coefficient of gamma_t(Q(w)) = M_m(w), also for the padded family (m = 2, 4)", bad == 0, "%d instances, %d with value 1" % (tot, ones))

# minimum rank of the padded span (m = 2, B = 4 standing for 32t^2+2): every nonzero combination has rank >= B
def altrank(X, n):
    rows = [0] * n
    for m in X:
        a = (m & -m).bit_length() - 1; b = m.bit_length() - 1
        rows[a] ^= 1 << b; rows[b] ^= 1 << a
    rk, _, _ = rank_and_kernel(rows)
    return rk
bad = 0
for trial in range(50):
    m = 2; Bsz = 6
    w = [[[int(rng.random() < 0.5) for k in range(m)] for j in range(m)] for i in range(m)]
    C = [{(1 << j) | (1 << (m + k)) for j in range(m) for k in range(m) if w[i][j][k]} for i in range(m)]
    Cp = []
    for i in range(m):
        base = 2 * m + Bsz * i
        Cp.append(C[i] ^ {(1 << (base + 2 * q)) | (1 << (base + 2 * q + 1)) for q in range(Bsz // 2)})
    for mask in range(1, 1 << m):
        X = set()
        for i in range(m):
            if mask >> i & 1: X ^= Cp[i]
        if altrank(X, 2 * m + Bsz * m) < Bsz: bad += 1
check("Thm E: nonzero combinations of A_i = C_i + H_i have rank >= B (toy sizes)", bad == 0)

print("ALL PASS" if ok else "SOME FAIL")
