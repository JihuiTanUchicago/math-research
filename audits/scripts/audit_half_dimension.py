#!/usr/bin/env python3
"""Second AI audit: numerical checks for proofs/HALF_DIMENSION.md (R004).
2-forms over F2 are frozensets of two-bit masks; Lambda^4 elements are
frozensets of four-bit masks.  Standard library only.  Seeded."""
import random, itertools
rnd = random.Random(2026113004)

def span_rank(vecs):
    """rank of a list of int bit vectors"""
    piv = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)
def kernel(vecs):
    """basis of {lambda : sum lambda_i vecs_i = 0}, as int masks over indices"""
    piv = {}; ker = []
    for i, v in enumerate(vecs):
        tag = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; tag ^= piv[h][1]
            else: piv[h] = (v, tag); break
        if not v: ker.append(tag)
    return ker
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0: R ^= {a | b}
    return frozenset(R)
def pairs(n): return [(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n)]
def iota(x, C):          # contraction of a 2-form by covector mask x -> vector mask
    v = 0
    for m in C:        # iota_x(z_a z_b) = x_a z_b + x_b z_a
        b = m & x
        while b:
            i = b & -b; v ^= m ^ i; b ^= i
    return v
def form_rank(C, n): return span_rank([iota(1 << i, C) for i in range(n)])
def ev(x, y, C):         # (x wedge y)(C) = y(iota_x C)
    return bin(iota(x, C) & y).count('1') & 1
def enc(S):              # frozenset of masks -> int bit vector (bit index = mask)
    v = 0
    for m in S: v ^= 1 << m
    return v
def dec(v):
    out = set(); 
    while v:
        h = v.bit_length() - 1; out.add(h); v ^= 1 << h
    return frozenset(out)

# ---------- (a) Lemma H3: pure linear algebra on alternating tensors -------
def rand_alt(N, k):
    """alternating N x N matrix (list of row ints) of rank <= 2k"""
    M = [0] * N
    for _ in range(k):
        a = rnd.randrange(1, 1 << N); b = rnd.randrange(1, 1 << N)
        for i in range(N):
            if a >> i & 1: M[i] ^= b
            if b >> i & 1: M[i] ^= a
    return M
cnt = 0; boundary = 0
for trial in range(4000):
    N = rnd.choice([6, 8, 10])
    H = rand_alt(N, rnd.randint(0, 3)); Hp = rand_alt(N, rnd.randint(0, 3))
    if rnd.random() < 0.4:      # make the supports overlap
        Hp = [h ^ g for h, g in zip(rand_alt(N, 1), H)] if rnd.random() < 0.5 else Hp
    T = [a ^ b for a, b in zip(H, Hp)]
    dU, dUp, dS = span_rank(H), span_rank(Hp), span_rank(T)
    if dUp > dU: H, Hp, dU, dUp = Hp, H, dUp, dU
    assert dS % 2 == 0
    r = dS // 2
    dUUp = dU + dUp - span_rank(H + Hp)          # dim(U cap U')
    c, cp = dU - dUUp, dUp - dUUp
    dSU = dS + dU - span_rank(T + H)             # dim(S cap U)
    assert dSU == 2 * r - cp and dSU >= c and dSU >= r, (dU, dUp, dS, dSU)
    cnt += 1; boundary += (dSU == r and r > 0)
print(f"H3: {cnt} random pairs (N in 6,8,10): dim(S cap U) = 2r - c', >= c, >= r all hold; equality dim = r > 0 in {boundary}")

# ---------- (b) H1, H1' on random kernel elements of mu --------------------
def test_H1(n, d, trials):
    P = pairs(n); nT = 0; tight = 0; rk_hist = {}
    for _ in range(trials):
        cs = []
        while len(cs) < d:
            C = frozenset(p for p in P if rnd.random() < 0.5)
            if span_rank([enc(x) for x in cs + [C]]) == len(cs) + 1: cs.append(C)
        idx = [(i, j) for i in range(d) for j in range(i + 1, d)]
        ker = kernel([enc(mul(cs[i], cs[j])) for i, j in idx])
        if not ker: continue
        for _ in range(3):
            lam = 0
            while not lam:
                lam = 0
                for k in ker:
                    if rnd.random() < 0.5: lam ^= k
            G = [[0] * d for _ in range(d)]
            for t, (i, j) in enumerate(idx):
                if lam >> t & 1: G[i][j] = G[j][i] = 1
            def Tmap(x, y):       # T(x wedge y) as int vector over pair masks
                v = 0
                for i in range(d):
                    if ev(x, y, cs[i]):
                        for j in range(d):
                            if G[i][j]: v ^= enc(cs[j])
                return v
            # support = image of T on E^* (pairs e_a wedge e_b span E^*)
            supp = [Tmap(1 << a, 1 << b) for a in range(n) for b in range(a + 1, n)]
            two_r = span_rank(supp); r = two_r // 2
            assert two_r == span_rank([sum(G[i][j] << j for j in range(d)) for i in range(d)])
            # basis of the support
            piv = {}
            for v in supp:
                w = v
                while w:
                    h = w.bit_length() - 1
                    if h in piv: w ^= piv[h]
                    else: piv[h] = w; break
            sb = list(piv.values())
            Sx = {}
            for x in range(1, 1 << n):
                imgs = [Tmap(x, 1 << b) for b in range(n)]
                dSx = span_rank(imgs)
                Kx = len(kernel([iota(x, dec(v)) for v in sb]))
                assert dSx == two_r - Kx                       # H1 dimension
                # all elements of S_x: rank <= 4r (H1) and <= 2 dim S_x (H1')
                for y in range(1, 1 << n):
                    rk = form_rank(dec(Tmap(x, y)), n)
                    assert rk <= 4 * r and rk <= 2 * dSx, (rk, r, dSx)
                    tight += (rk == 2 * dSx and rk > 0)
                Sx[x] = (dSx, imgs)
            for _ in range(40):                                # H1' second claim
                x, xp = rnd.randrange(1, 1 << n), rnd.randrange(1, 1 << n)
                gens = Sx[x][1] + Sx[xp][1]
                for _ in range(20):
                    v = 0
                    for g in gens:
                        if rnd.random() < 0.5: v ^= g
                    assert form_rank(dec(v), n) <= 2 * Sx[x][0] + 2 * Sx[xp][0]
            nT += 1; rk_hist[two_r] = rk_hist.get(two_r, 0) + 1
    print(f"H1/H1': n={n}, dim of ambient span {d}: {nT} kernel elements T, ranks {sorted(rk_hist.items())}; "
          f"dim S_x = 2r - dim K_x and rank <= min(4r, 2 dim S_x) for all x,y; bound 2 dim S_x attained {tight} times")
test_H1(6, 6, 25)
test_H1(6, 8, 6)
test_H1(7, 10, 2)

# ---------- (c) non-vacuous consequence of H4 ------------------------------
# If c_1..c_r span U'' (all nonzero elements of rank > 4r), then every
# solution of sum_i c_i d_i = 0 (d_i in Lambda^2 V) must be the trivial one
# d_i = sum_j M_ij c_j with M symmetric: otherwise T = sum c_i ^ d_i is a
# nonzero kernel element of rank 2r' <= 2r whose support meets U'' in
# dimension >= r' (see the audit file), contradicting H4.
def test_H4(n, r, want):
    P = pairs(n); done = 0; tries = 0
    while done < want:
        tries += 1
        cs = [frozenset(p for p in P if rnd.random() < 0.5) for _ in range(r)]
        ok = True
        for lam in range(1, 1 << r):
            C = frozenset()
            for i in range(r):
                if lam >> i & 1: C = C ^ cs[i]
            if form_rank(C, n) <= 4 * r: ok = False; break
        if not ok: continue
        vecs = [enc_big(mul(cs[i], frozenset([p]))) for i in range(r) for p in P]
        sol = len(vecs) - span_rank(vecs)
        assert sol == r * (r + 1) // 2, (n, r, sol)
        done += 1
    print(f"H4 consequence: n={n}, r={r}: {done} random U'' (all nonzero ranks > {4*r}; {tries} tries): "
          f"solution space of sum c_i d_i = 0 has dimension exactly r(r+1)/2 = {r*(r+1)//2}")
_idx = {}
def enc_big(S):
    v = 0
    for m in S:
        if m not in _idx: _idx[m] = len(_idx)
        v ^= 1 << _idx[m]
    return v
for n, r, w in [(6, 1, 20), (7, 1, 20), (8, 1, 20), (10, 2, 12), (11, 2, 6), (14, 3, 2)]:
    _idx.clear(); test_H4(n, r, w)
# control: with a low-rank element in U'' nontrivial solutions do occur
_idx.clear(); n = 8; P = pairs(n)
c = frozenset([3, 12])     # z1 z2 + z3 z4, rank 4
vecs = [enc_big(mul(c, frozenset([p]))) for p in P]
print("control (rank 4, n=8): solution space dimension", len(vecs) - span_rank(vecs), "(> 1, so the rank hypothesis matters)")
print("ALL CHECKS PASSED")
