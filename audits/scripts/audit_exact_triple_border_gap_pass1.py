#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP_CHATGPT.md (ChatGPT round 68).
Exterior algebra over F2 = squarefree commutative algebra; an element is a set of bitmask monomials.
Tests (all over F2; standard library only; under 2 s):
 T1 annihilator fact used in Theorem D (degree-two annihilator of a quadratic of rank 2, 4, >= 6);
 T2 Lemma A: double contraction identity and the rank bound on explicit kernel elements;
 T3 Lemma B: rank identity (1) on random block data;
 T4 divided powers: Gamma additive-to-multiplicative, gamma_j(AB) = 0, gamma_j(lB) = 0 (j >= 2),
    gamma_3(i_v(AB)) = 0, negative control;
 T5 Theorem C: expansion of the curve and gamma_2t of the contraction (small anchors);
 T6 Theorem D, reverse containment (types (ii), (iii));
 T7 Theorem D, forward direction, INDEPENDENT of the proof: all order-by-order solutions of
    'A(lambda) B(lambda) divisible by lambda^k' (k = 2, 3) are sampled by linear algebra and the
    degree-k coefficient Q is tested against the predicted normal form:
      Case 2 (A0 = ab, B0 = ac):  Q mod (ab, ac)Lambda^2 is bc * (decomposable element of Lambda^2 Z);
      Case 1 (rank A0 = 4):        Q lies in A0 Lambda^2 + B0 Lambda^2;
 T8 Theorem E on the T7 arcs is the statement sigma(Q) <= k + 1; only the count of wedges is checked.
Usage: python3 audit_exact_triple_border_gap_pass1.py [seed]"""
import sys, random
from itertools import combinations
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 68)

def mul(x, y):
    r = set()
    for a in x:
        for b in y:
            if a & b == 0: r ^= {a | b}
    return r
def lin(*vs): return {1 << v for v in vs}
def mono(*vs):
    m = 0
    for v in vs: m |= 1 << v
    return {m}
def monos(n, d): return [sum(1 << i for i in c) for c in combinations(range(n), d)]
def rnd(n, d, p=0.5): return {m for m in monos(n, d) if rng.random() < p}
def contr(x, v): return {m ^ (1 << v) for m in x if m >> v & 1}
def rank_rows(rows):
    piv = {}; r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r
def qrank(q, n):   # rank of a quadratic (alternating matrix)
    rows = [0] * n
    for m in q:
        i, j = [k for k in range(n) if m >> k & 1]
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    return rank_rows(rows)
def vec(x, idx):
    v = 0
    for m in x: v |= 1 << idx[m]
    return v
class Span:
    def __init__(self): self.piv = {}
    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.piv: v ^= self.piv[h]
            else: return v
        return 0
    def add(self, v):
        v = self.reduce(v)
        if v: self.piv[v.bit_length() - 1] = v
        return bool(v)
    def dim(self): return len(self.piv)

ok = True
def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + str(info) if info != "" else ""))

# ---------------- T1 annihilator fact
def ann(C, n):
    M2 = monos(n, 2); i4 = {m: i for i, m in enumerate(monos(n, 4))}
    # kernel of D -> C D by elimination with tracking
    piv = {}; ker = []
    for j, m in enumerate(M2):
        v = vec(mul(C, {m}), i4); t = 1 << j
        while v:
            h = v.bit_length() - 1
            if h in piv: pv, pt = piv[h]; v ^= pv; t ^= pt
            else: piv[h] = (v, t); break
        if not v: ker.append({M2[i] for i in range(len(M2)) if t >> i & 1})
    return ker
res = []
for n, r in [(6, 3), (7, 3), (8, 3), (8, 4)]:
    C = set()
    for j in range(r): C ^= mono(2 * j, 2 * j + 1)
    k = ann(C, n); res.append((n, 2 * r, len(k), k[0] == C if len(k) == 1 else None))
check("T1 rank >= 6: annihilator is the line of C", all(x[2] == 1 and x[3] for x in res), res)
res = []
for n in (4, 5, 6, 7):
    C = mono(0, 1) ^ mono(2, 3); k = ann(C, n)
    res.append((n, len(k), all(m < 16 for q in k for m in q)))
check("T1 rank 4: annihilator has dimension 5 and lies in Lambda^2 D", all(x[1] == 5 and x[2] for x in res), res)
res = []
for n in (4, 6, 7):
    k = ann(mono(0, 1), n)
    res.append((n, len(k), n * (n - 1) // 2 - (n - 2) * (n - 3) // 2, all(m & 3 for q in k for m in q)))
check("T1 rank 2 (C = pq): annihilator = degree-two part of the ideal (p, q)", all(x[1] == x[2] and x[3] for x in res), res)

# ---------------- T2 Lemma A
n = 8; bad = 0
for _ in range(200):
    r = rng.randint(1, 3); AB = [(rnd(n, 2, .3), rnd(n, 2, .3)) for _ in range(r)]
    S = set()
    for A, B in AB: S ^= mul(A, B)
    x, y = rng.sample(range(n), 2)
    lhs = contr(contr(S, x), y); rhs = set()
    for A, B in AB:
        if (1 << x | 1 << y) in A: rhs ^= B
        if (1 << x | 1 << y) in B: rhs ^= A
        rhs ^= mul(contr(A, x), contr(B, y)) ^ mul(contr(A, y), contr(B, x))
    bad += lhs != rhs
check("T2 double contraction identity (200 random)", bad == 0)
def support_ranks(pairs, n):   # pairs: H = sum A ^ B ; returns (dim S, max rank over S)
    M2 = monos(n, 2); idx = {m: i for i, m in enumerate(M2)}
    gens = []
    for m in M2:              # H(ev_m) = sum A[m] B + B[m] A
        s = set()
        for A, B in pairs:
            if m in A: s ^= B
            if m in B: s ^= A
        gens.append(s)
    sp = Span(); basis = []
    for g in gens:
        if sp.add(vec(g, idx)): basis.append(g)
    mx = 0
    for c in range(1, 1 << len(basis)):
        s = set()
        for i, g in enumerate(basis):
            if c >> i & 1: s ^= g
        mx = max(mx, qrank(s, n))
    return len(basis), mx
n = 10; l = [lin(i) for i in range(n)]; P = lambda i, j: mul(l[i], l[j])
kers = {
 "(ab)^(ac)": [(P(0, 1), P(0, 2))],
 "(x0x1)^(x2x3)+(x0x2)^(x1x3)": [(P(0, 1), P(2, 3)), (P(0, 2), P(1, 3))],
 "the same + (x4x5+x6x7)^(x4x6+x5x7)": [(P(0, 1), P(2, 3)), (P(0, 2), P(1, 3)), (P(4, 5) ^ P(6, 7), P(4, 6) ^ P(5, 7))],
}
res = []
for name, pr in kers.items():
    S = set()
    for A, B in pr: S ^= mul(A, B)
    d, mx = support_ranks(pr, n); r = d // 2
    res.append((name, "mu=0" if not S else "mu!=0", "rank H", d, "max rank on S", mx, "bound 8r^2", 8 * r * r))
check("T2 Lemma A bound on explicit kernel elements", all(x[1] == "mu=0" and x[5] <= x[7] for x in res), res)

# ---------------- T3 Lemma B
bad = 0; tot = 0
for h in range(1, 6):
    for zdim in (0, 3, 6):
        for _ in range(30):
            N = 2 * h + zdim
            def alt(k):
                M = [[0] * k for _ in range(k)]
                for i in range(k):
                    for j in range(i):
                        M[i][j] = M[j][i] = rng.randint(0, 1)
                return M
            K0 = alt(h + zdim)           # on L = U + Z
            M = [[0] * N for _ in range(N)]
            for i in range(h): M[i][h + i] = M[h + i][i] = 1
            for i in range(h + zdim):
                for j in range(h + zdim): M[h + i][h + j] ^= K0[i][j]
            g = [[rng.randint(0, 1) for _ in range(N)] for _ in range(N)]   # arbitrary congruence (rank preserved iff g invertible; rank only)
            F = [row[h:] for row in K0[h:]]
            rk = lambda Mx: rank_rows([sum(b << j for j, b in enumerate(row)) for row in Mx])
            tot += 1; bad += rk(M) != 2 * h + rk(F)
check("T3 Lemma B rank identity (%d random)" % tot, bad == 0)

# ---------------- T4 divided powers
def Gamma(c, J):
    g = [{0}] + [set() for _ in range(J)]
    for m in c:
        for j in range(J, 0, -1):
            g[j] ^= mul(g[j - 1], {m})
    return g
def gmul(g, h, J):
    r = [set() for _ in range(J + 1)]
    for i in range(J + 1):
        for j in range(J + 1 - i): r[i + j] ^= mul(g[i], h[j])
    return r
n = 10; bad = [0] * 6
for _ in range(40):
    c, c2 = rnd(n, 3, .15), rnd(n, 3, .15)
    bad[0] += Gamma(c ^ c2, 3) != gmul(Gamma(c, 3), Gamma(c2, 3), 3)
    A, B = rnd(n, 2, .3), rnd(n, 2, .3); L = rnd(n, 1)
    g = Gamma(mul(A, B), 2); bad[1] += bool(g[2])
    g = Gamma(mul(L, B), 3); bad[2] += bool(g[2]) or bool(g[3])
    v = rng.randrange(n); g = Gamma(contr(mul(A, B), v), 3); bad[3] += bool(g[3])
    A2, B2 = rnd(n, 2, .3), rnd(n, 2, .3)
    g = Gamma(mul(A, B) ^ mul(A2, B2), 3); bad[4] += bool(g[3])
neg = Gamma(mono(0, 1, 2) ^ mono(3, 4, 5), 2)[2] == mono(0, 1, 2, 3, 4, 5)
neg2 = bool(Gamma(mono(0, 1, 2, 3) ^ mono(4, 5, 6, 7), 2)[2])
check("T4 Gamma(c+c') = Gamma(c)Gamma(c'); gamma_2(AB)=0; gamma_2,3(lB)=0; gamma_3(i_v AB)=0; gamma_3(AB+A'B')=0 (40 each)", bad[:5] == [0] * 5, bad[:5])
check("T4 negative controls (gamma_2 of two disjoint monomials is their product)", neg and neg2)

# ---------------- T5 Theorem C curve, anchors of rank 4
for t in (1, 2):
    nv = 0
    def new(k):
        global nv
        r = list(range(nv, nv + k)); nv += k; return r
    a = new(1)[0]; nv = 1; Q = set(); coef = [set() for _ in range(5)]; contr_a = set(); cubics = []
    for i in range(t):
        b, c, d, e = new(4); p = new(4); q = new(4)
        Pi = mono(p[0], p[1]) ^ mono(p[2], p[3]); Ri = mono(q[0], q[1]) ^ mono(q[2], q[3])
        Q ^= mul(mono(a, b), Pi) ^ mul(mono(a, c), Ri) ^ mono(b, c, d, e)
        Ai = [mono(a, b), mono(c, d), Ri]; Bi = [mono(a, c), mono(b, e), Pi]
        for j in range(3):
            for k in range(3): coef[j + k] ^= mul(Ai[j], Bi[k])
        cubics += [mul(lin(b), Pi), mul(lin(c), Ri)]
    prodc = {0}
    for cu in cubics: prodc = mul(prodc, cu)
    g = Gamma(contr(Q, a), 2 * t)
    check("T5 t=%d: numerator coefficients 0,1 vanish, coefficient 2 is Q_t; gamma_2t(i_a Q_t) = product of the 2t cubics != 0" % t,
          not coef[0] and not coef[1] and coef[2] == Q and g[2 * t] == prodc and prodc, (nv, len(Q), len(prodc)))

# ---------------- T6 Theorem D reverse containment
n = 8; bad = 0
for _ in range(100):
    Pq, Rq = rnd(n, 2), rnd(n, 2)
    a_, b_, c_ = 0, 1, 2; d_, e_ = rnd(n, 1), rnd(n, 1)
    A = [mono(a_, b_), mul(lin(c_), d_), Rq]; B = [mono(a_, c_), mul(lin(b_), e_), Pq]
    co = [set() for _ in range(5)]
    for j in range(3):
        for k in range(3): co[j + k] ^= mul(A[j], B[k])
    bad += bool(co[0]) or bool(co[1]) or co[2] != mul(A[0], Pq) ^ mul(B[0], Rq) ^ mul(mono(b_, c_), mul(d_, e_))
    A0 = mono(0, 1) ^ mono(2, 3); B0 = rng.choice([mono(0, 2), mono(0, 1) ^ mono(2, 3) ^ mono(0, 3), mono(1, 2) ^ mono(0, 3)])
    bad += bool(mul(A0, B0))
check("T6 types (ii), (iii) expansions (100 random; d, e arbitrary linear forms)", bad == 0)

# ---------------- T7 forward direction by order-by-order linear algebra
def forward(n, A0, B0, predicate, trials, label):
    M2 = monos(n, 2); M4 = monos(n, 4); i2 = {m: i for i, m in enumerate(M2)}; i4 = {m: i for i, m in enumerate(M4)}
    N2 = len(M2)
    tabA = [vec(mul(A0, {m}), i4) for m in M2]; tabB = [vec(mul(B0, {m}), i4) for m in M2]
    # linear map Phi(X, Y) = A0 Y + X B0 ; unknown vector = X | Y<<N2
    cols = [(tabB[i], 1 << i) for i in range(N2)] + [(tabA[i], 1 << (N2 + i)) for i in range(N2)]
    piv = {}; ker = []
    for v, t in cols:
        while v:
            h = v.bit_length() - 1
            if h in piv: pv, pt = piv[h]; v ^= pv; t ^= pt
            else: piv[h] = (v, t); break
        if not v: ker.append(t)
    def solve(target):     # particular solution of Phi = target, or None
        t = 0; v = target
        while v:
            h = v.bit_length() - 1
            if h not in piv: return None
            pv, pt = piv[h]; v ^= pv; t ^= pt
        return t
    W = Span()
    for v in tabA + tabB: W.add(v)
    def unpack(t): return ({M2[i] for i in range(N2) if t >> i & 1}, {M2[i] for i in range(N2) if t >> (N2 + i) & 1})
    def rker():
        t = 0
        for kv in ker:
            if rng.random() < .5: t ^= kv
        return t
    stats = {"k=2": 0, "k=2 Q not in W": 0, "k=3": 0, "k=3 Q not in W": 0, "fail": 0, "nonzero residue rank 2": 0}
    for _ in range(trials):
        A1, B1 = unpack(rker())
        assert not (mul(A0, B1) ^ mul(A1, B0))
        c11 = mul(A1, B1)
        # k = 2 : Q = A0 B2 + A1 B1 + A2 B0, A2, B2 arbitrary
        A2, B2 = rnd(n, 2), rnd(n, 2)
        Q = mul(A0, B2) ^ c11 ^ mul(A2, B0)
        okp, nz = predicate(Q, W, i4); stats["k=2"] += 1; stats["fail"] += not okp
        stats["k=2 Q not in W"] += bool(W.reduce(vec(Q, i4))); stats["nonzero residue rank 2"] += nz
        # k = 3 : need A0 B2 + A1 B1 + A2 B0 = 0
        t = solve(vec(c11, i4))
        if t is None: continue
        A2, B2 = unpack(t ^ rker())
        assert not (mul(A0, B2) ^ c11 ^ mul(A2, B0))
        A3, B3 = rnd(n, 2), rnd(n, 2)
        Q = mul(A0, B3) ^ mul(A1, B2) ^ mul(A2, B1) ^ mul(A3, B0)
        okp, nz = predicate(Q, W, i4); stats["k=3"] += 1; stats["fail"] += not okp
        stats["k=3 Q not in W"] += bool(W.reduce(vec(Q, i4))); stats["nonzero residue rank 2"] += nz
    check("T7 " + label, stats["fail"] == 0 and stats["k=3"] > 0, (("dim ker", len(ker)), stats))

def pred_case2(Q, W, i4):
    # coordinates a=0, b=1, c=2, Z = 3.. ; residue of Q modulo monomials containing ab or ac
    res = {m for m in Q if not ((m & 3) == 3 or (m & 5) == 5)}
    if any((m & 7) != 6 for m in res): return False, 0     # must be bc * Lambda^2 Z
    z = {m >> 3 for m in res}
    r = qrank(z, 8) if z else 0
    return r <= 2, int(r == 2)
def pred_case1(Q, W, i4):
    return W.reduce(vec(Q, i4)) == 0, 0
forward(7, mono(0, 1), mono(0, 2), pred_case2, 1500, "Case 2, n = 7 (Z of dimension 4): residue of Q mod (ab, ac) is bc * decomposable")
forward(8, mono(0, 1), mono(0, 2), pred_case2, 300, "Case 2, n = 8 (Z of dimension 5)")
forward(7, mono(0, 1) ^ mono(2, 3), mono(0, 2), pred_case1, 800, "Case 1, n = 7, rank B0 = 2: Q in A0 L2 + B0 L2")
forward(7, mono(0, 1) ^ mono(2, 3), mono(0, 2) ^ mono(1, 3), pred_case1, 800, "Case 1, n = 7, rank B0 = 4: Q in A0 L2 + B0 L2")
# negative control: a random quartic fails the Case 2 predicate
cnt = sum(not pred_case2(rnd(7, 4), None, None)[0] for _ in range(200))
check("T7 negative control: random quartics rejected by the Case 2 predicate", cnt >= 190, cnt)
# T8: wedge count of Theorem E
check("T8 sum over d_i <= k of (k - d_i + 1) <= (k+1) t", all(sum(k - d + 1 for d in ds if d <= k) <= (k + 1) * len(ds)
      for k in range(5) for ds in ([0], [0, 1], [2, 0, 5], [0, 0, 0, 0])))
# arithmetic of Theorem C
check("arithmetic: 8(6t-1)^2 < 288 t^2 + 2 for 1 <= t < 10^4; n(t=1) = 585",
      all(8 * (6 * t - 1) ** 2 < 288 * t * t + 2 for t in range(1, 10000)) and 1 + 4 + 2 * 290 == 585)
print("ALL PASS" if ok else "SOME FAIL")
