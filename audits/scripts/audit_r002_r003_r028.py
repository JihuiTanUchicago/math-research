#!/usr/bin/env python3
"""Second AI audit: checks for proofs/LOW_RANK_REPRESENTATIVE.md (R002),
proofs/KERNEL_SUPPORT_RANK.md (R003) and proofs/ADDITIVITY_HIGH_RANK.md
(R028, Lemma K and the linear algebra of steps 2, 3).
Standard library only, seeded.  2-forms on F2^n are integers whose bits are
indexed by pairs i<j (the same encoding serves Lambda^2 V and Lambda^2 V^*,
paired by the dot product of coefficient vectors, which is the pairing
<z_i^* ^ z_j^*, z_k z_l> of KERNEL_SUPPORT_RANK.md)."""
import random, itertools
rnd = random.Random(2026113005)
par = lambda v: bin(v).count('1') & 1

def setup(n):
    P = [(i, j) for i in range(n) for j in range(i + 1, n)]
    idx = {p: k for k, p in enumerate(P)}
    return P, idx
def rows(f, n, P):                      # alternating matrix of a 2-form
    R = [0] * n
    for k, (i, j) in enumerate(P):
        if f >> k & 1: R[i] |= 1 << j; R[j] |= 1 << i
    return R
def rk(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)
def rank_table(n, P):
    return bytes(rk(rows(f, n, P)) for f in range(1 << len(P)))
def mul(a, b, n, P, idx4):              # product of two 2-forms -> Lambda^4 (int)
    out = 0
    for k, (i, j) in enumerate(P):
        if not a >> k & 1: continue
        for l, (p, q) in enumerate(P):
            if b >> l & 1 and len({i, j, p, q}) == 4:
                out ^= 1 << idx4[tuple(sorted((i, j, p, q)))]
    return out

# ---- (1) rank(beta + c_M) = 2 rank(I + M) -------------------------------
for r in (1, 2, 3, 4):
    n = 2 * r + 2; P, idx = setup(n)
    for _ in range(300):
        M = [[rnd.randrange(2) for _ in range(r)] for _ in range(r)]
        f = 0
        for i in range(r):
            for j in range(r):
                if (i == j) ^ M[i][j]: f |= 1 << idx[(i, r + j)]   # x_i = e_i, y_j = e_{r+j}
        IM = [sum(((i == j) ^ M[i][j]) << j for j in range(r)) for i in range(r)]
        assert rk(rows(f, n, P)) == 2 * rk(IM)
print("(1) rank(beta + c_M) = 2 rank(I+M): 1200 random M, r = 1..4: ok")

# ---- (2) R002 exhaustive for n = 4, 5 ------------------------------------
# q(1) = q(2) = 1, q(d) = 2 for 3 <= d <= 5.  For n <= 5 all ranks are <= 4,
# so R002 is the statement: every affine subspace of codimension <= 2 of the
# space of alternating forms contains a form of rank <= 2.
for n in (4, 5):
    P, idx = setup(n); N = len(P); RT = rank_table(n, P)
    low = 0                               # bitmask over forms: rank <= 2
    for f in range(1 << N):
        if RT[f] <= 2: low |= 1 << f
    half = {}
    for w in range(1, 1 << N):            # functional <w, .>
        m = 0
        for f in range(1 << N):
            if par(f & w): m |= 1 << f
        half[w] = m
    full = (1 << (1 << N)) - 1
    ncos = 0
    for w in range(1, 1 << N):            # codimension 1
        for m in (half[w], full ^ half[w]):
            assert m & low; ncos += 1
    seen = 0
    for w1 in range(1, 1 << N):           # codimension 2: unordered {w1,w2,w1^w2}
        for w2 in range(w1 + 1, 1 << N):
            if w1 ^ w2 < w2: continue     # count each 2-dim space of functionals once (w1 < w2 < w1^w2)
            seen += 1
            for a in (half[w1], full ^ half[w1]):
                for b in (half[w2], full ^ half[w2]):
                    assert a & b & low; ncos += 1
    print(f"(2) R002 exhaustive, n={n}: all {ncos} cosets of all subspaces W^perp of codimension 1 and 2 ({seen} of codimension 2) contain a form of rank <= 2")

# ---- (3) R002 sampled for n = 6 (d <= 5) and the proof chain of R003 -----
n = 6; P, idx = setup(n); N = len(P); RT = rank_table(n, P)
Q4 = [c for c in itertools.combinations(range(n), 4)]; idx4 = {c: k for k, c in enumerate(Q4)}
q = lambda d: max(r for r in range(0, 10) if r * (r + 1) // 2 <= d)
def coset_min(Wb, phi):
    """min-rank form beta with <beta, W_i> = phi_i; brute force over all forms"""
    best = None
    for f in range(1 << N):
        if all(par(f & w) == p for w, p in zip(Wb, phi)):
            if best is None or RT[f] < RT[best]: best = f
            if RT[best] == 0: break
    return best
worst = {}
for d in (1, 2, 3, 4, 5):
    for _ in range(40):
        while True:
            Wb = [rnd.randrange(1, 1 << N) for _ in range(d)]
            if rk(Wb) == d: break
        for phi in itertools.product((0, 1), repeat=d):
            b = coset_min(Wb, phi)
            assert RT[b] <= 2 * q(d), (d, Wb, phi)
            worst[d] = max(worst.get(d, 0), RT[b])
print("(3a) R002 sampled, n=6: 40 random W per d, all functionals; max minimal rank found per d:", worst, "bounds", {d: 2 * q(d) for d in worst})

def iota(x, f):                          # contraction of a 2-form by covector mask -> vector mask
    R = rows(f, n, P); v = 0
    for i in range(n):
        if x >> i & 1: v ^= R[i]
    return v
def wedge(u, w):                         # u ^ w for covector masks -> 2-form int
    f = 0
    for k, (i, j) in enumerate(P):
        if ((u >> i & 1) & (w >> j & 1)) ^ ((u >> j & 1) & (w >> i & 1)): f |= 1 << k
    return f
def normal_form(b):
    """b = sum_k x_k ^ y_k with 2 * (#terms) = rank b"""
    out = []
    while b:
        k = (b & -b).bit_length() - 1; i, j = P[k]
        R = rows(b, n, P); x, y = R[i], R[j]      # iota_{e_i} b, iota_{e_j} b
        out.append((x, y)); b ^= wedge(x, y)
    return out
for _ in range(300):
    b = rnd.randrange(1 << N); nf = normal_form(b)
    assert 2 * len(nf) == RT[b]
    s = 0
    for x, y in nf: s ^= wedge(x, y)
    assert s == b

# exhaustive s = 1: independent ordered pairs (A,B) with AB = 0
prod_rows = {}
cnt = 0; kd = {}; maxr = 0
basis2 = [1 << k for k in range(N)]
for A in range(1, 1 << N):
    img = [mul(A, e, n, P, idx4) for e in basis2]
    # kernel of B -> AB
    piv = {}; ker = []
    for k, v in enumerate(img):
        tag = 1 << k
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; tag ^= piv[h][1]
            else: piv[h] = (v, tag); break
        if not v: ker.append(tag)
    kd.setdefault(RT[A], set()).add(len(ker))
    # all B in the kernel
    for c in range(1 << len(ker)):
        B = 0
        for t in range(len(ker)):
            if c >> t & 1: B ^= ker[t]
        if B in (0, A): continue
        cnt += 1
        m = max(RT[A], RT[B], RT[A ^ B]); maxr = max(maxr, m)
        assert m <= 4
print(f"(3b) R003, s=1, n=6 exhaustive: {cnt} ordered independent pairs with AB=0 (repository: 878,850); max rank in span {maxr} <= 4; dim ker(B -> AB) by rank of A: { {k: sorted(v) for k, v in sorted(kd.items())} }")

# proof chain of R003 on kernel elements of rank 2 and 4 (n = 6)
def kernel_elements(m):
    """random C_1..C_m; all T = sum t_ij C_i ^ C_j in ker mu, as alternating m x m matrices"""
    while True:
        C = [rnd.randrange(1, 1 << N) for _ in range(m)]
        if rk(C) == m: break
    prs = [(i, j) for i in range(m) for j in range(i + 1, m)]
    piv = {}; ker = []
    for k, (i, j) in enumerate(prs):
        v = mul(C[i], C[j], n, P, idx4); tag = 1 << k
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; tag ^= piv[h][1]
            else: piv[h] = (v, tag); break
        if not v: ker.append(tag)
    return C, prs, ker
def apply_T(C, prs, t, phi_form):        # T(<beta, .>) for T = sum t_ij C_i ^ C_j
    out = 0
    for k, (i, j) in enumerate(prs):
        if t >> k & 1:
            if par(phi_form & C[i]): out ^= C[j]
            if par(phi_form & C[j]): out ^= C[i]
    return out
done = {2: 0, 4: 0}; tries = 0
while min(done.values()) < 25 and tries < 4000:
    tries += 1
    m = rnd.choice((3, 4, 5, 6)); C, prs, ker = kernel_elements(m)
    if not ker: continue
    t = 0
    for g in ker:
        if rnd.randrange(2): t ^= g
    if not t: t = ker[0]
    tm = [0] * m
    for k, (i, j) in enumerate(prs):
        if t >> k & 1: tm[i] |= 1 << j; tm[j] |= 1 << i
    two_s = rk(tm)
    if two_s not in done or done[two_s] >= 25: continue
    s = two_s // 2
    # support W = {T(phi)}; basis
    sup = set()
    for e in basis2: sup.add(apply_T(C, prs, t, e))
    Wb = []; piv = {}
    for v in sup:
        w = v
        while w:
            h = w.bit_length() - 1
            if h in piv: w ^= piv[h]
            else: piv[h] = w; Wb.append(v); break
    assert len(Wb) == two_s                       # rank of T = dim of support
    for phi in itertools.product((0, 1), repeat=two_s):
        beta = coset_min(Wb, phi)                 # minimal-rank representative of the functional on W
        assert RT[beta] <= 2 * q(two_s)           # R002 with d = 2s
        nf = normal_form(beta)
        Cel = apply_T(C, prs, t, beta)            # depends only on phi restricted to W:
        other = rnd.choice([f for f in range(1 << N) if all(par(f & w) == p for w, p in zip(Wb, phi))][:64])
        assert apply_T(C, prs, t, other) == Cel
        tot = 0
        for x, y in nf:
            Lk = apply_T(C, prs, t, wedge(x, y))
            assert RT[Lk] <= 4 * s                # R001 with Q = 0 (vacuous for s = 2 at n = 6)
            tot ^= Lk
        assert tot == Cel and RT[Cel] <= 4 * s * len(nf)
    done[two_s] += 1
print(f"(3c) R003 proof chain, n=6: kernel elements tested by rank {done}: rank T = dim support; T(phi) depends only on phi|W; minimal representative has rank <= 2q(2s); C = sum_k L_k; rank L_k <= 4s")

# ---- (4) R028: linear algebra used in steps 2 and 3 ----------------------
def rand_alt(Nn, k, lo, hi):
    """alternating Nn x Nn matrix supported on coordinates lo..hi-1, rank <= 2k"""
    M = [0] * Nn
    for _ in range(k):
        a = rnd.randrange(1 << (hi - lo)) << lo; b = rnd.randrange(1 << (hi - lo)) << lo
        for i in range(Nn):
            if a >> i & 1: M[i] ^= b
            if b >> i & 1: M[i] ^= a
    return M
for _ in range(3000):
    Nn = 12; cut = rnd.randint(2, 10)
    H1 = rand_alt(Nn, rnd.randint(0, 3), 0, cut); H2 = rand_alt(Nn, rnd.randint(0, 3), cut, Nn)
    g = list(range(Nn)); rnd.shuffle(g)          # hide the block structure by a random congruence
    G = [rnd.randrange(1, 1 << Nn) for _ in range(Nn)]
    if rk(G) < Nn: continue
    def cong(M):
        # G M G^T
        GM = []
        for r_ in G:
            v = 0
            for i in range(Nn):
                if r_ >> i & 1: v ^= M[i]
            GM.append(v)
        return [sum((par(GM[i] & G[j])) << j for j in range(Nn)) for i in range(Nn)]
    A, B = cong(H1), cong(H2)
    assert rk(A) + rk(B) == rk(A + B)            # supports independent
    assert rk([a ^ b for a, b in zip(A, B)]) == rk(A) + rk(B)
print("(4a) rank additivity for alternating tensors with independent supports: 3000 random cases ok")
n8 = 8; P8, idx8 = setup(n8)
for _ in range(2000):
    u = 0; b = 0
    for k, (i, j) in enumerate(P8):
        if j < 4 and rnd.randrange(2): u |= 1 << k
        if i >= 4 and rnd.randrange(2): b |= 1 << k
    assert rk(rows(u ^ b, n8, P8)) == rk(rows(u, n8, P8)) + rk(rows(b, n8, P8))
print("(4b) rank(b + u) = rank b + rank u for 2-forms in disjoint variables: 2000 random cases ok")
