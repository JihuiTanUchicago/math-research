#!/usr/bin/env python3
"""Second pass on proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (LB25, LB26).
Standard library only.  New angle: the hand argument 'B inside P_a and
B -> D_a is an isomorphism' (the only step of LB25 that pass 1 checked by
hand only) is tested by exact linear algebra, without the reduction.

U1  For a = 0, 1, 2 and each of the 343 spaces L_a (one line per block) with
    block generators l_0, l_1, l_2: the COMPLETE affine solution space of
    T_a = l_0 B_0 + l_1 B_1 + l_2 B_2, (B_0, B_1, B_2) in (Lambda^2 W)^3,
    is computed (108 unknowns, 84 equations).  Claim of the file: for every
    solution the image of B_j in Lambda^2(W / L_a) is the block volume d_j.
    Linear test: the particular solution maps to (d_0, d_1, d_2) and every
    kernel solution maps to 0.
U2  Without the structural lemma: for random 3-dimensional L (not one line
    per block) the system T_a in L.Lambda^2 W has no solution (sample), and
    for random bases of an admissible L the images of the B_j are the
    transformed d_j (the 'change the basis and compensate' sentence).
U3  LB26, first paragraph, on lifts: degree-one cubics in a deleted group lie
    in W.im(beta): the rank-eight witness (four groups), and random lifts of
    random quartics.
W = variables 0..8 = y0 y1 y2 z0 z1 z2 w0 w1 w2 (U1, U2); U3 uses 12 variables.
"""
import itertools, random
rng = random.Random(7)
def mul(a, b):
    out = set()
    for u in a:
        for v in b:
            if not u & v: out ^= {u | v}
    return out
def vec(a):
    v = 0
    for m in a: v |= 1 << m
    return v
def solve(cols, target):
    """cols: list of ints (images of unknowns); returns (particular mask or None, kernel masks)"""
    piv = {}; ker = []
    for i, v in enumerate(cols):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
        if not v: ker.append(c)
    v = target; c = 0
    while v:
        h = v.bit_length() - 1
        if h not in piv: return None, ker
        v ^= piv[h][0]; c ^= piv[h][1]
    return c, ker
def rank(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)

N = 9
PAIRS = [(1 << i) | (1 << j) for i, j in itertools.combinations(range(N), 2)]
def T(a):   # blocks of T_a: {y_b, z_{a+b}, w_{a+2b}}
    return [(b, 3 + (a + b) % 3, 6 + (a + 2 * b) % 3) for b in range(3)]
def lin(mask): return {1 << i for i in range(N) if mask >> i & 1}

def quotient_map(L):
    """L: list of 3 linear forms as bitmasks over variables, independent.
    Returns function sending a set of monomials to its image in the exterior
    algebra on W / L (coordinates: non-pivot variables)."""
    red = {}
    for l in L:
        for p, r in red.items():
            if l >> p & 1: l ^= r
        p = l.bit_length() - 1
        for q in list(red):
            if red[q] >> p & 1: red[q] ^= l
        red[p] = l
    sub = {p: lin(r ^ (1 << p)) for p, r in red.items()}   # x_p -> sum of the others
    def img(elem):
        out = set()
        for m in elem:
            term = {0}
            for i in range(N):
                if m >> i & 1:
                    term = mul(term, sub[i] if i in sub else {1 << i})
                    if not term: break
            out ^= term
        return out
    return img

def system(Ta, ls):
    cols = []
    for j in range(3):
        for p in PAIRS:
            cols.append(vec(mul(ls[j], {p})))
    return solve(cols, vec(Ta))
def unpack(c):
    return [{PAIRS[i] for i in range(36) if c >> (36 * j + i) & 1} for j in range(3)]

def U1():
    total = bad = 0; kd = {}
    for a in range(3):
        blocks = T(a)
        Ta = {(1 << u) | (1 << v) | (1 << w) for u, v, w in blocks}
        for cs in itertools.product(range(1, 8), repeat=3):
            lm = [sum(1 << blocks[j][k] for k in range(3) if cs[j] >> k & 1) for j in range(3)]
            ls = [lin(m) for m in lm]
            img = quotient_map(lm)
            # block volume in the quotient: image of any product of two block variables
            # that are independent modulo the line; computed as image of the three pair products,
            # which must all be 0 or the same nonzero element d_j
            d = []
            for j in range(3):
                ims = {frozenset(img({(1 << u) | (1 << v)})) for u, v in itertools.combinations(blocks[j], 2)}
                ims.discard(frozenset())
                assert len(ims) == 1
                d.append(set(next(iter(ims))))
            part, ker = system(Ta, ls)
            total += 1
            kd[len(ker)] = kd.get(len(ker), 0) + 1
            ok = part is not None and [img(b) for b in unpack(part)] == d
            ok = ok and all(not img(b) for k in ker for b in unpack(k))
            ok = ok and rank([vec(x) for x in d]) == 3
            bad += not ok
    print('U1 (a, L_a) cases:', total, '; solution-kernel dimensions:', kd, '; cases violating "image of B_j is d_j":', bad)

def U2(samples=400):
    nosol = tested = 0
    for _ in range(samples):
        a = rng.randrange(3); blocks = T(a)
        Ta = {(1 << u) | (1 << v) | (1 << w) for u, v, w in blocks}
        while True:
            lm = [rng.randrange(1, 512) for _ in range(3)]
            if rank(lm) == 3: break
        # one line per block?
        sp = {0}
        for l in lm: sp |= {s ^ l for s in sp}
        bm = [sum(1 << v for v in blk) for blk in blocks]
        adm = all(any(s and s & ~b == 0 for s in sp) for b in bm)
        if adm: continue
        tested += 1
        part, ker = system(Ta, [lin(m) for m in lm])
        nosol += part is None
    print('U2 random L not of the form one line per block:', tested, '; T_a not in L.Lambda^2 W:', nosol)
    bad = tested = 0
    for _ in range(300):
        a = rng.randrange(3); blocks = T(a)
        Ta = {(1 << u) | (1 << v) | (1 << w) for u, v, w in blocks}
        cs = [rng.randrange(1, 8) for _ in range(3)]
        lm = [sum(1 << blocks[j][k] for k in range(3) if cs[j] >> k & 1) for j in range(3)]
        img = quotient_map(lm)
        d = []
        for j in range(3):
            ims = {frozenset(img({(1 << u) | (1 << v)})) for u, v in itertools.combinations(blocks[j], 2)}
            ims.discard(frozenset()); d.append(set(next(iter(ims))))
        while True:
            M = [[rng.randrange(2) for _ in range(3)] for _ in range(3)]
            lp = [0, 0, 0]
            for i in range(3):
                for j in range(3):
                    if M[i][j]: lp[i] ^= lm[j]
            if rank(lp) == 3: break
        part, ker = system(Ta, [lin(m) for m in lp])
        tested += 1
        # T = sum_i l'_i B'_i = sum_j l_j (sum_i M_ij B'_i): so sum_i M_ij img(B'_i) must be d_j; span equal to D
        Bp = [img(b) for b in unpack(part)]
        for j in range(3):
            s = set()
            for i in range(3):
                if M[i][j]: s ^= Bp[i]
            bad += s != d[j]
        bad += any(img(b) for k in ker for b in unpack(k))
    print('U2 random bases of admissible L:', tested, '; violations of the transformed statement:', bad)

def U3():
    P12 = [(1 << i) | (1 << j) for i, j in itertools.combinations(range(12), 2)]
    def dec(m): return {P12[i] for i in range(66) if m >> i & 1}
    Q = {(1 << a) | (1 << 3 + b) | (1 << 6 + (a + b) % 3) | (1 << 9 + (a + 2 * b) % 3) for a in range(3) for b in range(3)}
    F = [13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
    Fs = [dec(f) for f in F]
    def test(Qf, S, label):
        res = []
        for g in range(4):
            kill = 7 << 3 * g
            beta = [{m for m in s if not m & kill} for s in S]
            others = [v for v in range(12) if not kill >> v & 1]
            gens = [vec(mul({1 << v}, b)) for v in others for b in beta]
            r0 = rank(gens)
            ok = True
            for a in range(3):
                xa = 1 << (3 * g + a)
                Ta = {m & ~xa for m in Qf if m & kill == xa}
                ok = ok and rank(gens + [vec(Ta)]) == r0
            # control: replace beta by a random space of the same dimension
            res.append(ok)
        return res
    s = set()
    for i in range(0, 8, 2): s ^= mul(Fs[i], Fs[i + 1])
    assert s == Q
    print('U3 rank-eight witness, degree-one cubics in W.im(beta) for groups x, y, z, w:', test(Q, Fs, 'witness'))
    allok = 0; ctrl = 0; n = 60
    for _ in range(n):
        S = [{p for p in P12 if rng.random() < .3} for _ in range(6)]
        Qf = set()
        for i in range(0, 6, 2): Qf ^= mul(S[i], S[i + 1])
        allok += all(test(Qf, S, 'random'))
        S2 = [{p for p in P12 if rng.random() < .3} for _ in range(6)]
        ctrl += all(test(Qf, S2, 'control'))
    print('U3 random rank-six lifts:', n, '; all four groups pass:', allok, '; control (unrelated six quadrics) passes:', ctrl)

if __name__ == '__main__':
    U1(); U2(); U3()
