#!/usr/bin/env python3
"""Audit pass 2 of proofs/FPT_STEP4_PROJECTION.md (second AI audit, run 265).

Angle left open by pass 1: the regime N >= n + 1, where the exponent set
R = {r, rB, rB^2 : 1 <= r <= N}, B = n + 1, has collisions (|R| < 3N).
Formal polynomials in alpha over F2 are Python ints (bit e = alpha^e).
(A) claim (ii) for ALL triples i < j < l of R and all a < b < c (not only T_r);
(B) claims (iii), (iv): lowest terms of entries, determinant nonzero, its
    lowest exponent, degree bounds, on random and on extreme targets;
(C) negative control, B = 2 and n = 7: omega(1,2,7) = omega(1,3,5) = 15, and
    for w = z1 z2 z7 + z1 z3 z5 the lowest terms alpha^{15 r} cancel in every
    T_r-coordinate (expected from (ii) before running: the lowest exponent is
    then > 15 r).  A first draft of this control used B = 3 and B = 2 with
    n = 5 and expected failures; there omega is still injective (B > n is
    sufficient, not necessary), and the determinant vanished in 0 of 100
    targets.  Those two lines are kept in the output.
    python3 audits/scripts/audit_fpt_step4_projection_pass2.py   (about 1 minute)
"""
import random, itertools

def clmul(a, b):
    if a.bit_count() > b.bit_count(): a, b = b, a
    r = 0
    while a:
        low = a & -a
        r ^= b << (low.bit_length() - 1)
        a ^= low
    return r
def low(p): return (p & -p).bit_length() - 1
def det(Mx):
    k = len(Mx); d = 0
    for s in itertools.permutations(range(k)):
        t = 1
        for c in range(k):
            t = clmul(t, Mx[s[c]][c])
            if not t: break
        d ^= t
    return d
def minor3(rows, cols):
    d = 0
    for p in itertools.permutations(cols):
        d ^= 1 << sum(r * a for r, a in zip(rows, p))
    return d

def run(n, N, rng, trials, B=None, expect_fail=False):
    B = B or n + 1
    R = sorted({x for r in range(1, N + 1) for x in (r, r * B, r * B * B)})
    triples = list(itertools.combinations(range(1, n + 1), 3))
    om = {t: B * B * t[0] + B * t[1] + t[2] for t in triples}
    order = sorted(triples, key=lambda t: om[t])
    inj = len(set(om.values())) == len(triples)
    T = [(r, r * B, r * B * B) for r in range(1, N + 1)]
    assert all(len(set(t)) == 3 and set(t) <= set(R) for t in T) and len(set(T)) == N
    # (A)
    if not expect_fail:
        for (i, j, l) in itertools.combinations(R, 3):
            for (a, b, c) in triples:
                p = minor3((i, j, l), (a, b, c))
                assert low(p) == l * a + j * b + i * c, 'claim (ii)'
    bad = 0; maxdeg = 0
    dimL3 = len(triples)
    for tr in range(trials):
        # target: W_3 of dimension N' <= min(N, dim), supports with sum of dims <= N
        Np = min(N, dimL3) if tr % 3 == 0 else rng.randint(1, min(N, dimL3))
        while True:
            ws = [rng.randrange(1, 1 << dimL3) for _ in range(Np)]
            piv = {}; basis = []
            for w in ws:
                while w:
                    h = low(w)
                    if h in piv: w ^= piv[h]
                    else: piv[h] = w; basis.append(w); break
            if len(basis) == Np: break
        mus = [om[order[low(w)]] for w in basis]
        Mx = []
        for r in range(1, Np + 1):
            row = []
            for w in basis:
                e = 0
                for b in range(dimL3):
                    if w >> b & 1: e ^= minor3(T[r - 1], order[b])
                row.append(e)
            Mx.append(row)
        if inj:
            for r in range(Np):
                for s in range(Np):
                    assert low(Mx[r][s]) == (r + 1) * mus[s], 'lowest term of an entry'
        d = det(Mx)
        if expect_fail:
            bad += d == 0
            continue
        assert d != 0, 'determinant of (iii) vanishes'
        assert low(d) == sum((r + 1) * m for r, m in enumerate(sorted(mus, reverse=True)))
        assert d.bit_length() - 1 <= 3 * N * N * B * B * n
        maxdeg = max(maxdeg, d.bit_length() - 1)
        # (iv): supports
        left = N; tot = 0
        while left > 0:
            k = rng.randint(1, min(left, n)); left -= k
            while True:
                vs = [rng.randrange(1, 1 << n) for _ in range(k)]
                piv = {}; bs = []
                for v in vs:
                    while v:
                        h = low(v)
                        if h in piv: v ^= piv[h]
                        else: piv[h] = v; bs.append(v); break
                if len(bs) == k: break
            Sx = [[sum(1 << (r * (a + 1)) for a in range(n) if v >> a & 1) for v in bs]
                  for r in range(1, k + 1)]
            for r in range(k):
                for s in range(k):
                    assert low(Sx[r][s]) == (r + 1) * (low(bs[s]) + 1)
            ds = det(Sx)
            assert ds != 0 and ds.bit_length() - 1 <= k * k * n
            tot += ds.bit_length() - 1
        assert tot <= N * N * n
    if expect_fail:
        print('control n=%d N=%d B=%d (omega injective: %s): determinant of (iii) identically zero in %d of %d targets'
              % (n, N, B, inj, bad, trials))
    else:
        print('n=%d N=%d B=%d |R|=%d (3N=%d): (ii) on all %d triples of R; %d targets: (iii), (iv) as claimed; max degree %d <= %d'
              % (n, N, B, len(R), 3 * N, len(list(itertools.combinations(R, 3))), trials, maxdeg, 3 * N * N * B * B * n))

rng = random.Random(265)
run(3, 4, rng, 20)
run(3, 6, rng, 20)
run(4, 5, rng, 150)
run(4, 7, rng, 100)
run(5, 6, rng, 60)
run(5, 7, rng, 12)
run(5, 3, rng, 100, B=3, expect_fail=True)
run(5, 3, rng, 100, B=2, expect_fail=True)
B = 2
for r in range(1, 6):
    e = minor3((r, r * B, r * B * B), (1, 2, 7)) ^ minor3((r, r * B, r * B * B), (1, 3, 5))
    assert e == 0 or low(e) > 15 * r
print('control B=2 n=7, w = z1z2z7 + z1z3z5: lowest term alpha^{15 r} cancels for r = 1..5 (as expected)')
print('all assertions passed')
