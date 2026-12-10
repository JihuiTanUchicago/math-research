"""Round 1795 (R835): finite check for 3-cycles. On span(C) of a directed 3-cycle x -> y -> z -> x the products are forced:
B(x, .) maps x, y, z to x, x, z; B(y, .) to x, y, y; B(z, .) to z, y, z (R797). R_2 meets span(C) in {0, x, y, z} plus a subset E of {x + y, x + z, y + z}
(x + y + z has rank 3 already on span(C)); which subset depends on the rest of the form. For each of the 8 subsets the program builds N_W on R_2 meets span(C),
computes its right kernel, and for each cycle node v lists the parity of the repair with target pred(v) (shift v + pred(v)) and with target v + pred(v) (shift pred(v)).
Usage: python3 r1795_tri.py"""
import itertools

x, y, z = 1, 2, 4
tab = {(x, x): x, (x, y): x, (x, z): z, (y, x): x, (y, y): y, (y, z): y, (z, x): z, (z, y): y, (z, z): z}


def B(u, v):
    out = 0
    for a in (x, y, z):
        if u & a:
            for b in (x, y, z):
                if v & b:
                    out ^= tab[(a, b)]
    return out


pred = {x: z, y: x, z: y}
for bits in range(8):
    E = [w for i, w in enumerate((x ^ y, x ^ z, y ^ z)) if (bits >> i) & 1]
    P = [0, x, y, z] + E
    n = len(P)
    N = [[1 if B(P[i], P[j]) == P[i] else 0 for j in range(n)] for i in range(n)]
    ker = []
    for m in range(1, 1 << n):
        if all(sum(N[i][j] for j in range(n) if (m >> j) & 1) % 2 == 0 for i in range(n)):
            ker.append(m)
    res = []
    for zz in ker:
        sup = [P[j] for j in range(n) if (zz >> j) & 1]
        odd = []
        for v in (x, y, z):
            for name, target in (("target pred", pred[v]), ("target v+pred", v ^ pred[v])):
                newrow = [1 if B(v, P[j]) == target else 0 for j in range(n)]
                oldrow = N[P.index(v)]
                par = sum((newrow[j] ^ oldrow[j]) for j in range(n) if (zz >> j) & 1) % 2
                if par:
                    odd.append((v, name))
        res.append((sup, odd))
    print("E =", E, "right kernel vectors:", len(ker))
    for sup, odd in res:
        print("   support", sup, "odd repairs", odd)
