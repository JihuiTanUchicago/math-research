#!/usr/bin/env python3
"""Second AI audit of proofs/R006_SHARP_FORCING.md (expanded proof, sections 4 to 6).
Planted test of the REVERSE direction as a chain of computations:
 forward decomposition (section 4) + syzygies (x x')(y y') + (x y)(x' y') = 0
 (these create nonzero gamma, nonzero R and nonzero kernel element K), mixed by
 random symplectic transvections.  Then, from the mixed factors only:
 K, D = Supp K, R, M = im R^sharp, test P cap (D+M) = 0 DIRECTLY (the rank
 hypothesis of the theorem is used in the proof only for this), lambda_i, h_i,
 alpha(h_i) = A_i, Gram = J_2s + 0_r, completion with L, final identity for Q_X.
The rank threshold itself (Theta) is NOT tested: sizes are far too small.
Also: probe construction of section 6 (constant rank 2l).
Forms: frozensets of bitmask monomials; X = bits 0..dx-1, Y = bits dx.."""
import random, itertools
rnd = random.Random(6006)
dx, s, r = 6, 1, 2; k = 2 * s + r; ell = 3; dy = 2 * ell + k - 1; n = dx + dy
XM = (1 << dx) - 1
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0: R ^= {a | b}
    return frozenset(R)
def add(*Fs):
    R = set()
    for F in Fs: R ^= set(F)
    return frozenset(R)
def bideg(F, i, j): return frozenset(m for m in F if bin(m & XM).count('1') == i and bin(m >> dx).count('1') == j)
def vec(v, off, d): return frozenset(1 << (off + i) for i in range(d) if v >> i & 1)
twoX = [(1 << a) | (1 << b) for a in range(dx) for b in range(a)]
twoY = [(1 << a) | (1 << b) for a in range(dx, n) for b in range(dx, a)]
def rnd2(mons): return frozenset(m for m in mons if rnd.random() < .5)
def rank(vs):
    piv = {}; 
    for v in vs:
        v = set(v)
        while v:
            m = max(v)
            if m in piv: v ^= piv[m]
            else: piv[m] = v; break
    return len(piv)
def rank2(F):
    rows = [0] * n
    for m in F:
        i = m.bit_length() - 1; j = (m ^ (1 << i)).bit_length() - 1
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    return rank([frozenset(b for b in range(n) if x >> b & 1) for x in rows])
def solve(rows, rhs, nv):
    """rows: ints (bit masks of variables); one solution of the F_2 system or None"""
    aug = [(rows[i] | (rhs[i] << nv)) for i in range(len(rows))]; piv = []
    for bit in range(nv):
        p = next((i for i in range(len(piv), len(aug)) if aug[i] >> bit & 1), None)
        if p is None: continue
        q = len(piv); aug[q], aug[p] = aug[p], aug[q]
        for i in range(len(aug)):
            if i != q and aug[i] >> bit & 1: aug[i] ^= aug[q]
        piv.append(bit)
    if any(a >> nv & 1 and not a & ((1 << nv) - 1) for a in aug): return None
    x = 0
    for q, bit in enumerate(piv):
        if aug[q] >> nv & 1: x |= 1 << bit
    return x
# probes, section 6
u = [1 << (dx + j) for j in range(ell)]; v = [1 << (dx + ell + j) for j in range(ell + k - 1)]
B = [frozenset(u[j] | v[j + i] for j in range(ell)) for i in range(k)]
for c in range(1, 1 << k):
    assert rank2(add(*[B[i] for i in range(k) if c >> i & 1])) == 2 * ell
print(f"section 6: k={k}, l={ell}: all {2**k-1} nonzero combinations of the probes have rank {2*ell}")
idxY = {m: i for i, m in enumerate(twoY)}
def ybits(F): return sum(1 << idxY[m] for m in F)
def trial():
    while True:
        A = [rnd2(twoX) for _ in range(k)]
        if rank(A[2 * s:]) == r: break
    F1, G1 = rnd2(twoX), rnd2(twoX); Hs = [rnd2(twoX) for _ in range(r)]
    Qres = add(mul(F1, G1), *[mul(A[2 * s + i], Hs[i]) for i in range(r)])
    QX = add(Qres, *[mul(A[2 * j], A[2 * j + 1]) for j in range(s)])
    Qhat = add(QX, *[mul(A[i], B[i]) for i in range(k)], *[mul(B[2 * j], B[2 * j + 1]) for j in range(s)])
    pairs = [(F1, G1)] + [(add(A[2 * j], B[2 * j + 1]), add(A[2 * j + 1], B[2 * j])) for j in range(s)] \
          + [(A[2 * s + i], add(Hs[i], B[2 * s + i])) for i in range(r)]
    for _ in range(2):   # syzygies
        x, x2 = (vec(rnd.randrange(1, 1 << dx), 0, dx) for _ in range(2))
        y, y2 = (vec(rnd.randrange(1, 1 << dy), dx, dy) for _ in range(2))
        pairs += [(mul(x, x2), mul(y, y2)), (mul(x, y), mul(x2, y2))]
    t = len(pairs)
    assert add(*[mul(F, G) for F, G in pairs]) == Qhat          # section 4 + syzygies
    psi = [z for p in pairs for z in p]                         # e_1,f_1,e_2,f_2,...
    def om(a, b):   # symplectic form on coordinate bitmasks
        return sum(((a >> 2*j) & 1) * ((b >> 2*j+1) & 1) ^ ((a >> 2*j+1) & 1) * ((b >> 2*j) & 1) for j in range(t)) & 1
    basis = [1 << i for i in range(2 * t)]
    for _ in range(40):
        w = rnd.randrange(1, 1 << 2 * t)
        basis = [b ^ (w if om(b, w) else 0) for b in basis]
    def Psi(h): return add(*[psi[i] for i in range(2 * t) if h >> i & 1])
    psi = [Psi(b) for b in basis]                               # mixed factors; from here on only psi is used
    assert add(*[mul(psi[2*j], psi[2*j+1]) for j in range(t)]) == Qhat
    al = [bideg(F, 2, 0) for F in psi]; ga = [bideg(F, 1, 1) for F in psi]; be = [bideg(F, 0, 2) for F in psi]
    # K and D
    def Ksharp(m):
        out = set()
        for j in range(t):
            if m in be[2*j]: out ^= set(be[2*j+1])
            if m in be[2*j+1]: out ^= set(be[2*j])
        for j in range(s):
            if m in B[2*j]: out ^= set(B[2*j+1])
            if m in B[2*j+1]: out ^= set(B[2*j])
        return frozenset(out)
    assert add(*[mul(be[2*j], be[2*j+1]) for j in range(t)]) == add(*[mul(B[2*j], B[2*j+1]) for j in range(s)])
    D = [Ksharp(m) for m in twoY]
    # R and M, with the formula for R^sharp(x_a ^ x_b)
    R = add(*[mul(ga[2*j], ga[2*j+1]) for j in range(t)])
    C = add(*[add(mul(al[2*j], be[2*j+1]), mul(al[2*j+1], be[2*j])) for j in range(t)])
    assert add(R, C) == add(*[mul(A[i], B[i]) for i in range(k)])           # (2,2) identity
    def gx(a, F): return frozenset(m >> dx << dx for m in F if m >> a & 1)  # gamma_x for x = dual of x_a
    M = []
    for m in twoX:
        img = frozenset(mm & ~XM for mm in R if mm & XM == m)
        a = m.bit_length() - 1; b = (m ^ (1 << a)).bit_length() - 1
        assert img == add(*[add(mul(gx(a, ga[2*j]), gx(b, ga[2*j+1])), mul(gx(b, ga[2*j]), gx(a, ga[2*j+1]))) for j in range(t)])
        assert rank2(img) <= 4 * t
        M.append(img)
    Z = [z for z in D + M if z]
    rz = rank(Z)
    if rank(Z + B) != rz + k: return None                        # P meets D+M: hypothesis fails at these toy sizes
    lam = []
    for i in range(k):
        x = solve([ybits(z) for z in Z] + [ybits(b) for b in B], [0] * len(Z) + [int(j == i) for j in range(k)], len(twoY))
        assert x is not None; lam.append(x)
    ev = lambda l, F: bin(l & ybits(F)).count('1') & 1
    h = [sum((ev(l, be[2*j+1]) << 2*j) | (ev(l, be[2*j]) << 2*j+1) for j in range(t)) for l in lam]
    def Al(hh): return add(*[al[i] for i in range(2 * t) if hh >> i & 1])
    assert all(Al(h[i]) == A[i] for i in range(k))               # alpha(h_i) = A_i
    for i in range(k):
        for j in range(k):
            assert om(h[i], h[j]) == int(i < 2 * s and j < 2 * s and i != j and i // 2 == j // 2)
    # completion: g_i in the orthogonal complement of h_1..h_2s, dual to the radical vectors
    g = []
    for i in range(r):
        rows = h; rhs = [0] * (2 * s) + [int(j == i) for j in range(r)]
        # omega(h_j, x) as a linear form in x: swap bits inside each pair
        sw = lambda a: sum((((a >> 2*j) & 1) << 2*j+1) | (((a >> 2*j+1) & 1) << 2*j) for j in range(t))
        x = solve([sw(a) for a in rows], rhs, 2 * t); assert x is not None; g.append(x)
    hp = []
    for j in range(r):
        x = g[j]
        for i in range(j):                                       # L strictly upper triangular: L_ij = C_ij for i < j
            if om(g[i], g[j]): x ^= h[2 * s + i]
        hp.append(x)
    for i in range(r):
        for j in range(r):
            assert om(hp[i], hp[j]) == 0 and om(h[2*s+i], hp[j]) == int(i == j)
        assert all(om(h[j], hp[i]) == 0 for j in range(2 * s))
    # remaining pairs: symplectic basis of the orthogonal complement of everything found
    found = h + hp; sw = lambda a: sum((((a >> 2*j) & 1) << 2*j+1) | (((a >> 2*j+1) & 1) << 2*j) for j in range(t))
    comp = [x for x in range(1, 1 << 2 * t) if all(om(x, f) == 0 for f in found)] if 2 * t <= 16 else None
    uv = []
    while True:
        cand = [x for x in comp if all(om(x, y) == 0 for p in uv for y in p)]
        if not cand: break
        a = cand[0]; b = next(x for x in cand if om(a, x)); uv.append((a, b))
    assert len(uv) == t - s - r
    rhsQ = add(*[mul(A[2*j], A[2*j+1]) for j in range(s)], *[mul(A[2*s+i], Al(hp[i])) for i in range(r)],
               *[mul(Al(a), Al(b)) for a, b in uv])
    assert rhsQ == QX                                            # final identity of section 5
    return (t, rz, any(ga), bool(R), max(rank2(z) for z in Z) if Z else 0)
ok = bad = 0; stats = set()
for _ in range(60):
    res = trial()
    if res is None: bad += 1
    else: ok += 1; stats.add(res[:1] + res[2:4])
print(f"section 5 chain: {ok} planted instances verified end to end (t, gamma != 0, R != 0) = {sorted(stats)}; {bad} instances skipped because P meets D+M at toy sizes")
