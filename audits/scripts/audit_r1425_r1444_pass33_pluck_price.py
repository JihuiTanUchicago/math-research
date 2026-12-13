#!/usr/bin/env python3
"""Audit pass 33 (run 199), independent recomputation of the n^(c sqrt k) pricing quoted by R477 (Section 295)
from audit run 105, and a test of the auditor's own step 'P >= p^(-C(l,2)) petals suffice'.

Setting: n = 2^bits, k = round(ln n), p with C(n,k) p^C(k,2) = 1; AND unions of at most l vertices,
Erdos-Rado term bound L = l! P^l, negative part kappa = L^2 [k]_(l+1)/[n]_(l+1).
Variant A (run 105): P = p^(-C(l,2)) (one plucking step errs with probability <= 1/e).
Variant B: the inequality c adv <= S (kappa + max_g P[delta^+_g]) needs S * P[delta^+] <= adv/2, i.e.
  (1 - p^C(l,2))^P <= 1/(4 S), P = p^(-C(l,2)) ln(4 S); solved self-consistently for S.
Variant C: a gate makes up to L^2 plucking steps: P = p^(-C(l,2)) ln(4 S L^2).
Output: best exponent e with S = n^e, and the l attaining it. Standard library only, exact integers in logs.
"""
import math
def lfall(a, j): return sum(math.log(a - i) for i in range(j))
def setting(bits):
    n = 2 ** bits; lnn = bits * math.log(2); k = round(lnn)
    lnC = lfall(n, k) - sum(math.log(i) for i in range(1, k + 1))
    lnp = -lnC / (k * (k - 1) / 2)
    return n, lnn, k, lnp
def best(bits, variant):
    n, lnn, k, lnp = setting(bits)
    out = (-1e9, 0)
    for l in range(2, k // 2 + 1):
        c2 = l * (l - 1) / 2
        gain = lfall(n, l + 1) - lfall(k, l + 1)          # ln of [n]_(l+1)/[k]_(l+1)
        lnfact = sum(math.log(i) for i in range(1, l + 1))
        lnS = 1.0
        for _ in range(200):                               # fixed point for ln S
            if variant == 'A': extra = 0.0
            elif variant == 'B': extra = math.log(max(math.log(4) + lnS, 1.0))
            else:
                lnL0 = lnfact + l * (-lnp * c2)
                extra = math.log(max(math.log(4) + lnS + 2 * lnL0, 1.0))
                for _ in range(50):
                    lnL0 = lnfact + l * (-lnp * c2 + extra)
                    extra = math.log(max(math.log(4) + lnS + 2 * lnL0, 1.0))
            lnL = lnfact + l * (-lnp * c2 + extra)
            new = max(gain - 2 * lnL, 0.0)
            if abs(new - lnS) < 1e-12: break
            lnS = 0.5 * (lnS + new)
        e = lnS / lnn
        if e > out[0]: out = (e, l)
    return k, math.exp(lnp), out
print("bits  k     p      A: e (l)      B: e (l)      C: e (l)    e_A/sqrt(k)  e_C/sqrt(k)")
for bits in (64, 256, 1024, 4096, 16384):
    r = {v: best(bits, v) for v in 'ABC'}
    k, p = r['A'][0], r['A'][1]
    print("%5d %5d %.4f  %6.2f (%3d)  %6.2f (%3d)  %6.2f (%3d)   %.3f       %.3f" % (
        bits, k, p, r['A'][2][0], r['A'][2][1], r['B'][2][0], r['B'][2][1], r['C'][2][0], r['C'][2][1],
        r['A'][2][0] / math.sqrt(k), r['C'][2][0] / math.sqrt(k)))
# positive error of one plucking step with empty core and P petals of size l: (1 - p^C(l,2))^P
print("check: (1 - x)^(1/x) -> 1/e:", (1 - 1e-9) ** 1e9)
