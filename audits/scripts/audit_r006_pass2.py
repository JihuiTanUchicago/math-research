#!/usr/bin/env python3
"""Audit pass 2 of proofs/R006_SHARP_FORCING.md (second AI audit, run 272).

Test A (Section 2 at a = 1, the case used for t = 1 and the only case of
small enough threshold to be decided exhaustively): for V = F_2^n,
n = 6, 7, 8, and F a bivector of each rank 2, 4, ..., compute the full
kernel of G -> F G on Lambda^2 V. Claim of Section 2 with a = 1: if
F G = 0 with F, G independent, then F, G, F + G have rank <= 4 q(2) = 4.
By GL_n invariance one representative F per rank suffices.

Test B: arithmetic of Sections 1, 6, 7: closed form of q, the bounds
Theta <= 24 sqrt2 t^(3/2), dim Y <= 24 sqrt2 t^(3/2) + 2t + 1, the R007
threshold <= (8 + 4 sqrt6) t^(3/2), monotonicity of Theta in t, and
Theta(1,0,1) = 12, over all admissible (t, s, r) with t <= 400.

Test C: probes of Section 6 for (k, l) in a small range: every nonzero
combination has rank exactly 2 l.

Exterior algebra over F_2 = squarefree commutative algebra; an element is
a set of bitmask monomials.
"""
import itertools, math, sys

def mul(a, b):
    out = set()
    for m in a:
        for n in b:
            if m & n == 0:
                out ^= {m | n}
    return out

def rank_gf2(rows):
    rows = list(rows); r = 0
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r

def biv_rank(G, n):
    """rank of the alternating matrix of a bivector (set of 2-bit masks)"""
    rows = [0] * n
    for m in G:
        i = m.bit_length() - 1; j = (m ^ (1 << i)).bit_length() - 1
        rows[i] |= 1 << j; rows[j] |= 1 << i
    return rank_gf2(rows)

def kernel_of_mult(F, n):
    pairs = [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
    quads = {}
    for c in itertools.combinations(range(n), 4):
        quads[sum(1 << i for i in c)] = len(quads)
    # column vectors: image of each basis pair, tagged with identity part
    N = len(pairs)
    vecs = []
    for idx, p in enumerate(pairs):
        img = 0
        for q in mul(F, {p}):
            img |= 1 << quads[q]
        vecs.append((img, 1 << idx))
    piv = {}; ker = []
    for img, tag in vecs:
        while img:
            h = img.bit_length() - 1
            if h in piv:
                img ^= piv[h][0]; tag ^= piv[h][1]
            else:
                piv[h] = (img, tag); break
        if not img: ker.append(tag)
    return pairs, ker

def testA():
    ok = True
    for n in (6, 7, 8):
        for h in range(1, n // 2 + 1):
            F = {(1 << (2 * i)) | (1 << (2 * i + 1)) for i in range(h)}
            pairs, ker = kernel_of_mult(F, n)
            d = len(ker)
            # reduce kernel basis so enumeration is plain
            worst = 0; count = 0
            Fmask = 0
            for idx, p in enumerate(pairs):
                if p in F: Fmask |= 1 << idx
            for c in range(1, 1 << d):
                g = 0
                for b in range(d):
                    if c >> b & 1: g ^= ker[b]
                if g == Fmask: continue
                G = {pairs[i] for i in range(len(pairs)) if g >> i & 1}
                assert not mul(F, G)
                count += 1
                worst = max(worst, 2 * h, biv_rank(G, n), biv_rank(G ^ F, n))
            status = "ok" if (count == 0 or worst <= 4) else "VIOLATION"
            if status != "ok": ok = False
            print(f"A: n={n} rank F={2*h}: dim ker(F.)={d}, independent G: {count}, "
                  f"max rank in span(F,G): {worst if count else '-'}  [{status}]")
    return ok

def q(d):
    h = 0
    while (h + 1) * (h + 2) // 2 <= d: h += 1
    return h

def Theta(t, s, k): return 4 * (t + s) * q(2 * t + 2 * s) + 4 * t * q(2 * t + k)

def testB():
    ok = True
    for d in range(0, 5000):
        if q(d) != (math.isqrt(8 * d + 1) - 1) // 2: ok = False
        if q(d) ** 2 > 2 * d: ok = False
    n = 0
    for t in range(1, 401):
        for s in range(0, t + 1):
            for r in range(0, t - s + 1):
                k = 2 * s + r; n += 1
                th = Theta(t, s, k)
                if th * th > 2 * 24 * 24 * t ** 3: ok = False
                if k >= 1:
                    l = th // 2 + 1
                    if not (2 * l > th): ok = False
                    dimY = 2 * l + k - 1
                    if (dimY - 2 * t - 1) ** 2 > 2 * 24 * 24 * t ** 3 and dimY > 2 * t + 1: ok = False
                if t > 1 and s + r <= t - 1 and Theta(t - 1, s, k) > th: ok = False
                if s == 0:
                    # (8 + 4 sqrt6) t^{3/2}: compare with exact rational bound via floats with margin
                    if th > (8 + 4 * math.sqrt(6)) * t ** 1.5 + 1e-9: ok = False
    print(f"B: q closed form and q(d)^2 <= 2d for d < 5000; {n} triples (t,s,r), t <= 400: "
          f"bounds of Sections 6, 7 and monotonicity in t: {'ok' if ok else 'VIOLATION'}; "
          f"Theta(1,0,1) = {Theta(1,0,1)}, Theta(1,1,2) = {Theta(1,1,2)}")
    return ok and Theta(1, 0, 1) == 12

def testC():
    ok = True; cases = 0
    for k in range(1, 6):
        for l in range(1, 6):
            nu, nv = l, l + k - 1
            n = nu + nv
            B = []
            for i in range(1, k + 1):
                B.append({(1 << j) | (1 << (nu + j + i - 1)) for j in range(l)})
            for c in range(1, 1 << k):
                S = set()
                for i in range(k):
                    if c >> i & 1: S ^= B[i]
                cases += 1
                if biv_rank(S, n) != 2 * l: ok = False
    print(f"C: probes, 1 <= k, l <= 5: {cases} nonzero combinations, all of rank 2l: {'ok' if ok else 'VIOLATION'}")
    return ok

if __name__ == "__main__":
    a = testA(); b = testB(); c = testC()
    print("ALL OK" if (a and b and c) else "FAILURE")
    sys.exit(0 if (a and b and c) else 1)
