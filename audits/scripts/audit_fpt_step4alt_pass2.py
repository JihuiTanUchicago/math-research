#!/usr/bin/env python3
"""Second AI audit, pass 2, of proofs/FPT_STEP4_ALTERNATIVE.md (three-point evaluation).

New angle relative to pass 1 (audit_fpt_step3_4alt.py): no use of the polynomial P_T at all.
 T1  one round at the PRESCRIBED field size h = ceil(log2(12 n 2^D)) for parameters beyond the
     exhaustive range of earlier passes (n = 8, D = 3, 4; n = 10, D = 5): random (W_1, W_3) with
     dim W_1 + dim W_3 = D, random a in K^3, injectivity of pi_a on W_1 and of Lambda^3 pi_a on
     W_3 decided by linear algebra in F_2^{3h} and Lambda^3 F_2^{3h}. Claim tested: the fraction
     of good a is >= 2/3 (A4).
 T2  two composed rounds with explicit coordinates (auditor remark 1 of pass 1: the second round
     uses the monomial F_2-basis of K_0^3): n = 8, D = 2, n_1 = 27, n_2 = 33. Claim tested (A6):
     if a is good for (W_1, W_3) and b is good for (pi_a W_1, Lambda^3 pi_a W_3), then the
     composite is good for (W_1, W_3); and the fraction of good pairs is >= (2/3)^2.
 T3  adversarial W_3: spans of decomposable trivectors on a common 4-space and W_1 inside it
     (the structured case of R008, where W_3 = im J is built from the S_j).
 T0  negative controls with fields that are too small.
 T4  arithmetic of A5 / A7 and of the paper's remark d <= min(n, 256(D+1)) over a grid.
Standard library only. Run: python3 audits/scripts/audit_fpt_step4alt_pass2.py   (about 1 min)
"""
import random, math, itertools, sys
random.seed(20261218)

def irreducible(h):
    def pmod(a, b):
        db = b.bit_length()
        while a.bit_length() >= db:
            a ^= b << (a.bit_length() - db)
        return a
    for p in range((1 << h) | 1, 1 << (h + 1), 2):
        if all(pmod(p, q) for q in range(2, 1 << (h // 2 + 1))):
            return p
    raise ValueError

class GF:
    def __init__(s, h):
        s.h = h; s.mod = irreducible(h); s.size = 1 << h
    def mul(s, a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a >> s.h: a ^= s.mod
        return r

def field_for(n, D):
    return GF(math.ceil(math.log2(12 * max(1, n) * 2 ** D)))

def round_images(K, n, a):
    """images of e_0..e_{n-1} under pi_a, as 3h-bit integers (monomial coordinates of K^3)."""
    imgs = []; pw = [1, 1, 1]
    for i in range(n):
        imgs.append(pw[0] | (pw[1] << K.h) | (pw[2] << (2 * K.h)))
        pw = [K.mul(pw[r], a[r]) for r in range(3)]
    return imgs

def apply_lin(imgs, v):
    r = 0; i = 0
    while v:
        if v & 1: r ^= imgs[i]
        v >>= 1; i += 1
    return r

def bits(x):
    out = []; i = 0
    while x:
        if x & 1: out.append(i)
        x >>= 1; i += 1
    return out

def wedge3_image(imgs, T):
    """Lambda^3 pi (T); T = set of sorted triples; result = frozenset of sorted triples."""
    acc = set()
    for (i, j, k) in T:
        U, V, W = bits(imgs[i]), bits(imgs[j]), bits(imgs[k])
        for p in U:
            for q in V:
                if q == p: continue
                for r in W:
                    if r == p or r == q: continue
                    acc ^= {tuple(sorted((p, q, r)))}
    return acc

def rank_sets(vs):
    piv = {}; rk = 0
    for v in vs:
        v = set(v)
        while v:
            m = max(v)
            if m in piv: v ^= piv[m]
            else: piv[m] = v; rk += 1; break
    return rk

def rank_ints(vs):
    piv = {}; rk = 0
    for v in vs:
        while v:
            m = v.bit_length()
            if m in piv: v ^= piv[m]
            else: piv[m] = v; rk += 1; break
    return rk

def rand_indep_ints(n, d):
    while True:
        vs = [random.randrange(1, 1 << n) for _ in range(d)]
        if rank_ints(vs) == d: return vs

def rand_indep_trivectors(n, d, dense=True):
    triples = list(itertools.combinations(range(n), 3))
    while True:
        vs = []
        for _ in range(d):
            if dense: T = {t for t in triples if random.random() < 0.5}
            else: T = set(random.sample(triples, random.randint(1, 3)))
            vs.append(T)
        if all(vs) and rank_sets(vs) == d: return vs

def good(imgs, W1, W3):
    if rank_ints([apply_lin(imgs, v) for v in W1]) != len(W1): return False
    return rank_sets([wedge3_image(imgs, T) for T in W3]) == len(W3)

ok = True
print("T0 negative controls (the tester must be able to see a failure)")
K = GF(3); n = 8; f = 0; mism = 0
for a in itertools.product(range(8), repeat=3):
    fail = not good(round_images(K, n, list(a)), [0b10000001], [])   # v = e_0 + e_7, p_v = 1 + z^7
    f += fail; mism += (fail != all(a))                              # p_v(a_r) = 0 iff a_r != 0 in F_8
print(f"  F_8, n=8, W_1 = <e_0 + e_7>, all 512 a: failures {f} (expected 7^3 = 343), mismatches {mism}")
ok &= (f == 343 and mism == 0)
K = GF(4); f = tot = 0
for s in range(40):
    W3 = rand_indep_trivectors(8, 4, dense=True)
    a = [random.randrange(K.size) for _ in range(3)]
    f += not good(round_images(K, 8, a), [], W3); tot += 1
print(f"  F_16 (far below the prescribed 2048), n=8, dim W_3 = 4: failures {f} of {tot} (expected > 0)")
ok &= (f > 0)

print("T1 one round at the prescribed field size (no use of P_T)")
for (n, D, samples) in [(8, 3, 40), (8, 4, 30), (10, 5, 12)]:
    K = field_for(n, D); g = 0; tot = 0
    for s in range(samples):
        d1 = random.randint(0, D); d3 = D - d1
        W1 = rand_indep_ints(n, d1); W3 = rand_indep_trivectors(n, d3, dense=(s % 2 == 0))
        a = [random.randrange(K.size) for _ in range(3)]
        g += good(round_images(K, n, a), W1, W3); tot += 1
    print(f"  n={n} D={D} h={K.h} |K|={K.size}: good a in {g} of {tot} samples (claim >= 2/3)")
    ok &= (3 * g >= 2 * tot)

print("T2 two composed rounds, explicit monomial coordinates in round 2")
n, D = 8, 2
K0 = field_for(n, D); n1 = 3 * K0.h; K1 = field_for(n1, D); n2 = 3 * K1.h
gg = tot = viol = 0
for s in range(25):
    d1 = random.randint(0, D); d3 = D - d1
    W1 = rand_indep_ints(n, d1); W3 = rand_indep_trivectors(n, d3, dense=(s % 2 == 0))
    a = [random.randrange(K0.size) for _ in range(3)]; b = [random.randrange(K1.size) for _ in range(3)]
    im1 = round_images(K0, n, a); im2 = round_images(K1, n1, b)
    comp = [apply_lin(im2, v) for v in im1]
    g1 = good(im1, W1, W3)
    # second round applied to the image spaces, computed without the composite
    W1b = [apply_lin(im1, v) for v in W1]; W3b = [wedge3_image(im1, T) for T in W3]
    g2 = g1 and good(im2, W1b, W3b)
    gc = good(comp, W1, W3)
    if g2 and not gc: viol += 1
    if gc and not g1: viol += 1          # composite injective forces round 1 injective
    # functoriality on the nose
    for T in W3:
        if wedge3_image(comp, T) != wedge3_image(im2, wedge3_image(im1, T)): viol += 1
    gg += gc; tot += 1
print(f"  n={n} D={D}: n_1={n1} (h={K0.h}), n_2={n2} (h={K1.h}); composite good in {gg} of {tot}; "
      f"violations of A6 / functoriality: {viol}")
ok &= (viol == 0) and (9 * gg >= 4 * tot)

print("T3 structured W_3 (decomposables on a common 4-space) and W_1 inside that 4-space")
n, D = 8, 4
K = field_for(n, D); g = tot = 0
for s in range(30):
    basis4 = rand_indep_ints(n, 4)
    def dec(u, v, w):
        acc = set()
        for p in bits(u):
            for q in bits(v):
                for r in bits(w):
                    if len({p, q, r}) == 3: acc ^= {tuple(sorted((p, q, r)))}
        return acc
    tri = [dec(*[basis4[i] for i in c]) for c in itertools.combinations(range(4), 3)]
    d3 = random.randint(1, 3); d1 = D - d3
    W3 = tri[:d3]; W1 = basis4[:d1]
    assert rank_sets(W3) == d3
    a = [random.randrange(K.size) for _ in range(3)]
    g += good(round_images(K, n, a), W1, W3); tot += 1
print(f"  n={n} D={D} |K|={K.size}: good a in {g} of {tot} (claim >= 2/3)")
ok &= (3 * g >= 2 * tot)

print("T4 arithmetic of A5, A7 and d <= min(n, 256(D+1)) when a round is performed")
bad = 0; maxJ = 0; cases = 0
grid_n = list(range(0, 3000)) + [2 ** e + s for e in range(12, 400, 3) for s in (-1, 0, 1)]
for D in list(range(0, 40)) + [100, 1000, 48 * 50 ** 2]:
    for n in grid_n:
        cases += 1
        seq = [n]
        while seq[-1] > 256 * (D + 1):
            x = 12 * max(1, seq[-1]) * 2 ** D
            h = (x - 1).bit_length()                    # exact ceil(log2 x) for integer x >= 1
            nxt = 3 * h
            if nxt > 3 * D + 3 * math.log2(seq[-1]) + 14 + 1e-9: bad += 1
            if 2 * nxt > seq[-1]: bad += 1              # halving
            seq.append(nxt)
        J = len(seq) - 1; maxJ = max(maxJ, J)
        if seq[-1] > 256 * (D + 1) or seq[-1] > n: bad += 1
        if J >= 1:
            if sum(seq[1:]) > 2 * seq[1]: bad += 1
            # family size 2^{sum n_j} against the explicit (24 n 2^D)^6
            if sum(seq[1:]) > 6 * (D + math.log2(24 * n)) + 1e-9: bad += 1
print(f"  {cases} pairs (n, D): violations {bad}; largest number of rounds {maxJ}")
ok &= (bad == 0)
print("ALL CHECKS PASSED" if ok else "FAILURE")
sys.exit(0 if ok else 1)
