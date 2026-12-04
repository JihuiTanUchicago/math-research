#!/usr/bin/env python3
"""Second AI audit, item 24c-3 (part 1): independent checks for
proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md (LB15, LB16) and _C_04.md
(LB17, LB18).  Standard library only.  Written without reading the
repository scripts phase_c3_check.py / phase_c4_check.py.

Exterior algebra over F_2 = squarefree commutative algebra.  A quadric is
a frozenset/set of 2-variable bitmasks; a quartic is a Python int whose
bits are indexed by quartic monomials (dictionary built on the fly).

Usage: audit_lb_phase_c_03_04.py [--p5] [--p5all]
  default : everything at p = 3 (LB15 for all 33 spaces + controls, LB16
            for p <= 13, LB17 complete, LB18 complete)
  --p5    : LB15 full-kernel check at p = 5 for 9 of the 33 spaces
  --p5all : LB15 full-kernel check at p = 5 for all 33 spaces
  (both flags also run LB17 at p = 5 for the three directions of C_04;
   --skip15 skips the p = 5 LB15 part)
"""
import itertools, sys, os

def rank_rows(rows):
    piv = {}; r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else:
                piv[h] = v; r += 1; break
    return r

class Ctx:
    """Q_p, the code, the spaces S_{ij|kl,P} and the multiplication map."""
    def __init__(self, p):
        self.p = p; self.N = p*p
        self.code = [(a, b, (a+b) % p, (a+2*b) % p) for a in range(p) for b in range(p)]
        self.m4 = {}
    def var(self, g, u): return 1 << (g*self.p + u)
    def e(self, i, j, c):          # e_{ij,c}
        return self.var(i, c[i]) | self.var(j, c[j])
    def F(self, c):
        return [self.e(i, j, c) for i in range(4) for j in range(i+1, 4)]
    def prod(self, A, B):
        """product of two quadrics (lists of 2-var masks) as int over quartic monomials"""
        cnt = {}
        for a in A:
            for b in B:
                if a & b == 0:
                    m = a | b
                    cnt[m] = cnt.get(m, 0) ^ 1
        v = 0
        for m, k in cnt.items():
            if k:
                if m not in self.m4: self.m4[m] = len(self.m4)
                v |= 1 << self.m4[m]
        return v
    def Qvec(self):
        v = 0
        for c in self.code:
            m = self.var(0,c[0]) | self.var(1,c[1]) | self.var(2,c[2]) | self.var(3,c[3])
            if m not in self.m4: self.m4[m] = len(self.m4)
            v |= 1 << self.m4[m]
        return v
    def space(self, part, P):
        """basis of S_{ij|kl,P}: list of (quadric, rowvec, colvec, isW) where
        rowvec / colvec are the coordinates on the monomial bases of E_ij / E_kl
        (indexed by codewords)."""
        (i, j), (k, l) = part
        p, N = self.p, self.N
        basis = []
        for n, c in enumerate(self.code):
            basis.append((self.F(c), 1 << n, 1 << n, True))
        for n, c in enumerate(self.code):
            basis.append(([self.e(i, j, c)], 1 << n, 0, False))
        for n, c in enumerate(self.code):
            basis.append(([self.e(k, l, c)], 0, 1 << n, False))
        for r in P:
            for u in range(p):
                for v in range(u+1, p):
                    basis.append(([self.var(r, u) | self.var(r, v)], 0, 0, False))
        return basis

def outer(r, c, N):
    t = 0
    while r:
        h = r.bit_length() - 1
        r ^= 1 << h
        t |= c << (h*N)
    return t

def eliminate(ctx, basis, want_ww=True):
    """Gaussian elimination of mu on Lambda^2 S with tags.
    tag = (pi-block as N*N-bit int) | (WW coordinates << N*N)."""
    N = ctx.N
    n = len(basis)
    piv = {}
    kernel = []
    wwidx = {}
    for a in range(n):
        for b in range(a+1, n):
            A, ra, ca, wa = basis[a]; B, rb, cb, wb = basis[b]
            v = ctx.prod(A, B)
            t = outer(ra, cb, N) ^ outer(rb, ca, N)
            if wa and wb:
                wwidx[(a, b)] = len(wwidx)
                t |= 1 << (N*N + wwidx[(a, b)])
            while v:
                h = v.bit_length() - 1
                if h in piv:
                    v ^= piv[h][0]; t ^= piv[h][1]
                else:
                    piv[h] = (v, t); break
            if not v: kernel.append(t)
    return piv, kernel, len(wwidx)

def reduce(piv, v, t=0):
    while v:
        h = v.bit_length() - 1
        if h in piv:
            v ^= piv[h][0]; t ^= piv[h][1]
        else:
            # not reducible at this bit: keep going below it
            low = v ^ (1 << h)
            lv, lt = reduce(piv, low, t)
            return lv | (1 << h), lt
    return 0, t

PARTS = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]

def lb15(p, plist=None, parts=PARTS, label=""):
    ctx = Ctx(p); N = ctx.N
    q = ctx.Qvec()
    ident = sum(1 << (n*N + n) for n in range(N))
    out = []
    for part in parts:
        for P in plist:
            basis = ctx.space(part, P)
            piv, kernel, nww = eliminate(ctx, basis)
            mask_pi = (1 << (N*N)) - 1
            allJ = (1 << nww) - 1
            rv, t = reduce(piv, q)
            in_image = (rv == 0)
            pi_ker_zero = all(k & mask_pi == 0 for k in kernel)
            ww_ok = all((k >> (N*N)) in (0, allJ) for k in kernel)
            lift_pi_I = in_image and (t & mask_pi) == ident
            lift_ww = (t >> (N*N)) in (0, allJ)
            out.append((part, P, len(basis), len(kernel), in_image, pi_ker_zero, ww_ok, lift_pi_I, lift_ww))
    return out

def show(tag, res, expect=True):
    good = 0
    for (part, P, dim, kd, im, pk, ww, lp, lw) in res:
        ok = im and pk and ww and lp and lw
        good += ok
        print("   %s part %s P %-9s dim S %3d ker mu %4d | Q in image %s, pi(ker)=0 %s, WW(ker) in <J> %s, pi(lift)=I %s"
              % (tag, part, P, dim, kd, im, pk, ww, lp))
    return good

print("== LB15, p = 3: all 3 partitions x 11 sets P with |P| <= 2 (complete kernel of mu on Lambda^2 S)")
Pl = [()] + [(r,) for r in range(4)] + list(itertools.combinations(range(4), 2))
res = lb15(3, Pl)
g = show("p=3", res)
print("  spaces passing all checks:", g, "of", len(res))
assert g == 33
print("== LB15 controls, p = 3: |P| = 3, 4 (outside the theorem; reported, not asserted)")
res = lb15(3, list(itertools.combinations(range(4), 3)) + [(0,1,2,3)], parts=PARTS[:1])
show("p=3 control", res)

if ("--p5" in sys.argv or "--p5all" in sys.argv) and "--skip15" not in sys.argv:
    if "--p5all" in sys.argv:
        pl5 = Pl; parts5 = PARTS
    else:
        pl5 = [(), (0, 1), (0, 2)]; parts5 = PARTS
    print("== LB15, p = 5")
    res = lb15(5, pl5, parts5)
    g = show("p=5", res)
    print("  spaces passing all checks:", g, "of", len(res))
    assert g == len(res)

# deformations F_c + alpha e_ij,c + beta e_kl,c
print("== C_03 computational paragraph: sum_{c<d} G_c G_d for G_c = F_c + alpha e_ij,c + beta e_kl,c")
for p in (3, 5):
    ctx = Ctx(p); q = ctx.Qvec()
    L = [[ctx.var(g, u) for u in range(p)] for g in range(4)]
    def lin2(A, B): return [a | b for a in A for b in B]
    l4 = ctx.prod(lin2(L[0], L[1]), lin2(L[2], L[3]))
    for part in PARTS:
        (i, j), (k, l) = part
        for al in (0, 1):
            for be in (0, 1):
                G = []
                for c in ctx.code:
                    s = set(ctx.F(c))
                    if al: s ^= {ctx.e(i, j, c)}
                    if be: s ^= {ctx.e(k, l, c)}
                    G.append(list(s))
                tot = 0
                for a in range(len(G)):
                    for b in range(a+1, len(G)):
                        tot ^= ctx.prod(G[a], G[b])
                want = (q ^ l4) if (al, be) == (0, 0) else 0
                assert tot == want, (p, part, al, be)
    print("  p =", p, ": Q + L1L2L3L4 for alpha = beta = 0, zero otherwise: True (3 partitions)")

# ---------------- LB16 ----------------
print("== LB16: rank K^Gamma and rank (K + K^Gamma)")
for p in (3, 5, 7, 11, 13):
    N = p*p
    I = [[int(a == b) for b in range(p)] for a in range(p)]
    Pm = [[int(b == (a+1) % p) for b in range(p)] for a in range(p)]
    K = lambda a, b, c, d: (I[a][b] & Pm[c][d]) ^ (Pm[a][b] & I[c][d])
    rk = []
    for mode in (0, 1, 2):
        rows = []
        for a in range(p):
            for b in range(p):
                v = 0
                for c in range(p):
                    for d in range(p):
                        x = 0
                        if mode in (0, 2): x ^= K(a, b, c, d)
                        if mode in (1, 2): x ^= K(a, d, c, b)
                        if x: v |= 1 << (c*p + d)
                rows.append(v)
        rk.append(rank_rows(rows))
    print("  p = %2d: rank K = %d, rank K^Gamma = %d (N - p = %d), rank(K + K^Gamma) = %d (N - p + 2 = %d)"
          % (p, rk[0], rk[1], N-p, rk[2], N-p+2))
    assert rk == [2, N-p, N-p+2]
# modelling claim: (2,2) coefficients of F.E, F = sum_{a} F_{c: l_r(c) = l_s(c)}, E = sum P_ab x_a y_b on block (r,s) = (0,1)
p = 3; ctx = Ctx(p)
Fq = set()
for c in ctx.code:
    if c[0] == c[1]: Fq ^= set(ctx.F(c))
Eq = [ctx.var(0, a) | ctx.var(1, (a+1) % p) for a in range(p)]
cnt = {}
for a in Fq:
    for b in Eq:
        if a & b == 0: cnt[a | b] = cnt.get(a | b, 0) ^ 1
ok = True
I = [[int(a == b) for b in range(p)] for a in range(p)]
Pm = [[int(b == (a+1) % p) for b in range(p)] for a in range(p)]
K = lambda a, b, c, d: (I[a][b] & Pm[c][d]) ^ (Pm[a][b] & I[c][d])
for a in range(p):
    for c in range(a+1, p):
        for b in range(p):
            for d in range(b+1, p):
                m = ctx.var(0, a) | ctx.var(0, c) | ctx.var(1, b) | ctx.var(1, d)
                ok &= cnt.get(m, 0) == K(a, b, c, d) ^ K(a, d, c, b)
print("  p = 3: (2,2) coefficients of F.E on the block equal (K + K^Gamma)_{ab,cd}:", ok)
assert ok

# ---------------- LB17 ----------------
def mat_rank(m, N):
    return rank_rows([(m >> (r*N)) & ((1 << N) - 1) for r in range(N)])

def lb17(P, report_E=()):
    p = 3; ctx = Ctx(p); N = 9
    q = ctx.Qvec()
    basis = ctx.space(PARTS[0], P)
    piv, kernel, nww = eliminate(ctx, basis)
    mask_pi = (1 << 81) - 1
    assert all(k & mask_pi == 0 for k in kernel)
    piv = {h: (v, t & mask_pi) for h, (v, t) in piv.items()}
    ident = sum(1 << (n*N + n) for n in range(N))
    dist = {}; byrank = {}; exc = []
    extra = {}
    for mask in range(1, 512):
        E = [ctx.var(0, a) | ctx.var(2, b) for a in range(3) for b in range(3) if mask >> (3*a + b) & 1]
        erank = rank_rows([(mask >> (3*a)) & 7 for a in range(3)])
        # v -> E v mod im mu0, with pi tags of a preimage of the reducible part
        piv2 = {}; fib = []
        for (A, ra, ca, wa) in basis:
            v, t = reduce(piv, ctx.prod(E, A))
            while v:
                h = v.bit_length() - 1
                if h in piv2:
                    v ^= piv2[h][0]; t ^= piv2[h][1]
                else:
                    piv2[h] = (v, t); break
            if not v: fib.append(t)
        # span of the tags
        sp = {}
        for t in fib:
            while t:
                h = t.bit_length() - 1
                if h in sp: t ^= sp[h]
                else: sp[h] = t; break
        gens = list(sp.values()); d = len(gens)
        best = 99
        for combo in range(1 << d):
            m = ident
            for k in range(d):
                if combo >> k & 1: m ^= gens[k]
            best = min(best, mat_rank(m, N))
        dist[(d, best)] = dist.get((d, best), 0) + 1
        byrank[(erank, d, best)] = byrank.get((erank, d, best), 0) + 1
        if best < 9: exc.append(mask)
        if mask in report_E:
            extra[mask] = len(kernel) + len(fib)
    return dist, byrank, exc, extra, len(kernel)

print("== LB17, p = 3, split 12|34, all 511 nonzero E in E_13 (pure indices 1-based below)")
# masks of x0z0, x0z0+x1z1, x0z0+x0z1 in the numbering bit 3a+b
d, br, exc, extra, k0 = lb17((1, 3), report_E=(1, 1 | 16, 1 | 2))
print("  P = {2,4}: (fiber dim, min rank) distribution:", sorted(d.items()))
print("     by rank of E (rank, dim, minrank):", sorted(br.items()))
print("     exceptional masks (bit 3a+b for x_a z_b):", exc)
print("     dim ker mu0 =", k0, "; full kernel dimension for E = x0z0, x0z0+x1z1, x0z0+x0z1:",
      extra[1], extra[17], extra[3])
assert sorted(d.items()) == [((0, 9), 501), ((1, 8), 10)]
assert sorted(exc) == [1, 2, 4, 8, 16, 32, 64, 128, 256, 511]
assert (extra[1], extra[17], extra[3]) == (176, 169, 177)
d, br, exc, extra, k0 = lb17((0, 1))
print("  P = {1,2}:", sorted(d.items()))
assert sorted(d.items()) == [((0,9),459),((1,7),15),((1,8),4),((1,9),3),((2,9),9),((3,6),3),((3,7),9),((3,8),9)]
d, br, exc, extra, k0 = lb17((0, 2))
print("  P = {1,3}:", sorted(d.items()))
assert sorted(d.items()) == [((9,5),27),((9,6),396),((9,7),78),((9,8),10)]


def lb17_dirs(p, P, Es):
    """LB17 for selected directions E (lists of (a, b) meaning x_a z_b) at any p."""
    ctx = Ctx(p); N = p*p
    basis = ctx.space(PARTS[0], P)
    piv, kernel, nww = eliminate(ctx, basis)
    mask_pi = (1 << (N*N)) - 1
    assert all(k & mask_pi == 0 for k in kernel)
    piv = {h: (v, t & mask_pi) for h, (v, t) in piv.items()}
    ident = sum(1 << (n*N + n) for n in range(N))
    out = []
    for Eab in Es:
        E = [ctx.var(0, a) | ctx.var(2, b) for a, b in Eab]
        piv2 = {}; fib = []
        for (A, ra, ca, wa) in basis:
            v, t = reduce(piv, ctx.prod(E, A))
            while v:
                h = v.bit_length() - 1
                if h in piv2: v ^= piv2[h][0]; t ^= piv2[h][1]
                else: piv2[h] = (v, t); break
            if not v: fib.append(t)
        sp = {}
        for t in fib:
            while t:
                h = t.bit_length() - 1
                if h in sp: t ^= sp[h]
                else: sp[h] = t; break
        gens = list(sp.values()); d = len(gens)
        assert d <= 10
        ranks = []
        for combo in range(1 << d):
            m = ident
            for k in range(d):
                if combo >> k & 1: m ^= gens[k]
            ranks.append(mat_rank(m, N))
        out.append((len(kernel) + len(fib), d, sorted(ranks)))
    return out

if "--p5" in sys.argv or "--p5all" in sys.argv:
    print("== LB17, p = 5, P = {2,4}: E = x0z0, x0z0+x1z1, x0z0+x0z1 (full kernel dim, fiber dim, block ranks on the fiber)")
    r = lb17_dirs(5, (1, 3), [[(0, 0)], [(0, 0), (1, 1)], [(0, 0), (0, 1)]])
    print("  ", r)
    assert [x[0] for x in r] == [1152, 1141, 1153]
    assert r[0][1:] == (1, [24, 25]) and r[1][1:] == (0, [25]) and r[2][1:] == (0, [25])

# ---------------- LB18 ----------------
print("== LB18 and the R034 witness")
here = os.path.dirname(os.path.abspath(__file__))
wfile = os.path.join(here, "..", "..", "experiments", "a-strength", "r332_Q3_t4_witness.txt")
p = 3; ctx = Ctx(p)
gi = {"x": 0, "y": 1, "z": 2, "w": 3}
quad = {}
for line in open(wfile):
    if "=" in line and line[0] in "AB":
        name, rhs = line.split("=")
        s = set()
        for term in rhs.split("+"):
            term = term.strip()
            m = ctx.var(gi[term[0]], int(term[1])) | ctx.var(gi[term[2]], int(term[3]))
            s ^= {m}
        quad[name.strip()] = sorted(s)
tot = 0
for k in "1234":
    tot ^= ctx.prod(quad["A"+k], quad["B"+k])
print("  A1B1 + A2B2 + A3B3 + A4B4 == Q_3:", tot == ctx.Qvec())
assert tot == ctx.Qvec()
m2 = {}
def v2(qd):
    v = 0
    for m in qd:
        if m not in m2: m2[m] = len(m2)
        v |= 1 << m2[m]
    return v
names = ["A1", "B1", "A2", "B2", "A3", "B3", "A4", "B4"]
U = [quad[n] for n in names]
print("  dim U =", rank_rows([v2(u) for u in U]))
assert rank_rows([v2(u) for u in U]) == 8
# masks of C_04 (bit = rank of the pair in the lexicographic order of the 66 pairs of x0..w2)
order = [(g, u) for g in range(4) for u in range(3)]
pairs = list(itertools.combinations(range(12), 2))
def lexmask(qd):
    v = 0
    for m in qd:
        idx = tuple(k for k, (g, u) in enumerate(order) if m & ctx.var(g, u))
        v |= 1 << pairs.index(idx)
    return v
printed = [13918220, 818701580, 35184506306580, 9077567999967512, 2199291691032,
           2305843558969770508, 9126805516, 576460769483818004]
lm = [lexmask(u) for u in U]
print("  masks printed in C_04 agree with the witness file (bit = lex rank of the pair):", lm == printed)
if lm != printed:
    # try the reversed bit convention before reporting a mismatch
    lm2 = [sum(1 << (65 - pairs.index(tuple(k for k, (g, u) in enumerate(order) if m & ctx.var(g, u)))) for m in u) for u in U]
    print("     reversed convention agrees:", lm2 == printed)
    span_same = rank_rows(lm + printed) == 8
    print("     (informative) printed masks span the same space under the first convention:", span_same)
# annihilators inside U
def comb(mask):
    s = set()
    for k in range(8):
        if mask >> k & 1: s ^= set(U[k])
    return sorted(s)
elems = {mask: comb(mask) for mask in range(1, 256)}
hist = {}
for mask, A in elems.items():
    prods = [ctx.prod(A, U[k]) for k in range(8)]
    piv = {}; ker = []
    for k, v in enumerate(prods):
        t = 1 << k
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; t ^= piv[h][1]
            else: piv[h] = (v, t); break
        if not v: ker.append(t)
    hist[len(ker)] = hist.get(len(ker), 0) + 1
    if len(ker) == 1: assert ker[0] == mask
print("  dim of {B in U : AB = 0} over the 255 nonzero A in U:", sorted(hist.items()), "(always span(A))")
assert hist == {1: 255}
# outside dimension relative to the 18 spaces of LB15 with |P| = 2
res = {}
for part in PARTS:
    ds = []
    for P in itertools.combinations(range(4), 2):
        basis = ctx.space(part, P)
        rows = [v2(b[0]) for b in basis]
        r0 = rank_rows(rows)
        r1 = rank_rows(rows + [v2(u) for u in U])
        ds.append(r1 - r0)
    res[part] = ds
    print("  split", part, ": dim(U + S) - dim S over the six P:", ds)
assert res[PARTS[2]] == [6]*6 and res[PARTS[0]] == [8]*6 and res[PARTS[1]] == [8]*6
# Schur-complement step of LB18: for H_U nondegenerate alternating (here the standard
# symplectic form in the basis A1,B1,...,A4,B4) and any vector a, the bordered matrix
# [[H_U, a],[a^T, 0]] has rank 8.
HU = [0]*8
for k in range(4):
    HU[2*k] |= 1 << (2*k+1); HU[2*k+1] |= 1 << (2*k)
ok = True
for a in range(1, 256):
    rows = [HU[i] | ((a >> i & 1) << 8) for i in range(8)] + [a]
    ok &= rank_rows(rows) == 8
print("  bordered matrix [[H_U, a],[a^T, 0]] has rank 8 for all 255 nonzero a:", ok)
assert ok
print("ALL CHECKS PASSED")
