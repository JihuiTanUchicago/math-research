#!/usr/bin/env python3
"""Audit run 190: independent checks for rounds 1129, 1130 of proofs/STATUS_ROUTE_B_CLAUDE.md
(Lemmas BP1 and LW1 of proofs/SLICE_FUNCTIONS_CLAUDE.md). Standard library only.

lw1 : simulate the protocol of Lemma LW1 (i), (ii) and count the bits exchanged
      (exhaustive for n <= 8, random for larger n).
bp1 : exact error probability of the replacement [uv] AND [wz] -> [{u,v,w,z}] under the planted
      model on the e-slice, by full enumeration (small m), compared with the lower bound of BP1.
"""
import sys, random, itertools
from fractions import Fraction
from math import comb, ceil, log2

def proto_i(x, y, idx):
    """x, y: lists of bits; idx: list of coordinates with sum x > sum y on idx.
    Returns (i, bits). Alice knows only x, Bob only y; the transcript is the only shared data."""
    bits = 0
    I = list(idx)
    while len(I) > 1:
        L, R = I[:len(I)//2], I[len(I)//2:]
        a = sum(x[i] for i in L)                 # Alice sends |x_L|
        bits += max(1, ceil(log2(len(L) + 1)))
        left = a > sum(y[i] for i in L)          # Bob answers one bit
        bits += 1
        I = L if left else R
    return I[0], bits

def lw1(nmax_exh=8, trials=20000):
    worst = {}
    for n in range(2, nmax_exh + 1):
        w_bits = 0
        for xm in range(1 << n):
            x = [(xm >> i) & 1 for i in range(n)]
            for ym in range(1 << n):
                y = [(ym >> i) & 1 for i in range(n)]
                if sum(x) > sum(y):
                    i, b = proto_i(x, y, range(n))
                    assert x[i] == 1 and y[i] == 0
                    w_bits = max(w_bits, b)
                elif sum(x) == sum(y) and xm != ym:
                    for i in range(n):           # (ii): every possible answer i of the general game
                        if x[i] != y[i]:
                            if x[i] == 1:
                                j, b = i, 0
                            else:
                                j, b = proto_i(x, y, [t for t in range(n) if t != i])
                            assert x[j] == 1 and y[j] == 0
                            w_bits = max(w_bits, b)
        worst[n] = w_bits
        print("n = %2d exhaustive: all pairs correct, max bits %d, (log2 n + 1)^2 = %.1f"
              % (n, w_bits, (log2(n) + 1) ** 2))
    rnd = random.Random(1)
    for n in (64, 257, 1000):
        mb = 0
        for _ in range(trials // 10):
            x = [rnd.randint(0, 1) for _ in range(n)]
            y = [rnd.randint(0, 1) for _ in range(n)]
            if sum(x) < sum(y): x, y = y, x
            if sum(x) == sum(y):
                d = [i for i in range(n) if x[i] != y[i]]
                if not d: continue
                i = rnd.choice(d)
                if x[i] == 1: continue
                j, b = proto_i(x, y, [t for t in range(n) if t != i])
            else:
                j, b = proto_i(x, y, range(n))
            assert x[j] == 1 and y[j] == 0
            mb = max(mb, b)
        print("n = %4d random: all correct, max bits %d, (log2 n + 1)^2 = %.1f" % (n, mb, (log2(n) + 1) ** 2))

def bp1():
    print("m k e | exact P(uv, wz in G, uw not in G) | exact P(error) | bound (1-3k(k-1)/(m(m-1))) e'(e'-1)(N'-e')/(N'(N'-1)(N'-2)) | q^2(1-q)")
    for m, k, e in ((5, 3, 5), (6, 3, 6), (6, 3, 8), (6, 4, 9), (7, 3, 7)):
        pairs = list(itertools.combinations(range(m), 2))
        pid = {p: i for i, p in enumerate(pairs)}
        u, v, w, z = 0, 1, 2, 3
        four = [pid[p] for p in itertools.combinations((u, v, w, z), 2)]
        b_uv, b_wz, b_uw = pid[(0, 1)], pid[(2, 3)], pid[(0, 2)]
        ck = comb(k, 2); e1 = e - ck; N1 = len(pairs) - ck
        tot = 0; a = 0; err = 0
        for K in itertools.combinations(range(m), k):
            Kp = set(pid[p] for p in itertools.combinations(K, 2))
            rest = [i for i in range(len(pairs)) if i not in Kp]
            for extra in itertools.combinations(rest, e1):
                G = Kp | set(extra)
                tot += 1
                if b_uv in G and b_wz in G:
                    if b_uw not in G: a += 1
                    if not all(f in G for f in four): err += 1
        A = Fraction(a, tot); E = Fraction(err, tot)
        q = Fraction(e1, N1)
        bound = (1 - Fraction(3 * k * (k - 1), m * (m - 1))) * Fraction(e1 * (e1 - 1) * (N1 - e1), N1 * (N1 - 1) * (N1 - 2))
        ok = (A >= bound) and (E >= A)
        print("%d %d %d | %.5f | %.5f | %.5f | %.5f | %s" % (m, k, e, A, E, bound, q * q * (1 - q), "OK" if ok else "VIOLATION"))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("lw1", "all"): lw1()
    if mode in ("bp1", "all"): bp1()
