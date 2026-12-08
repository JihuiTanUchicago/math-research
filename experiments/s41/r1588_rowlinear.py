"""Round 1588: R630 checks.
V_a = [W_ad y]_(c in C, d in D2) with (W_ad y)[c] = G_R[c,d] sum_(b, d2) G_L[a,b] y[b,d2] G_R[c,d2] G_R[d2,d] Pi3(a d2, b c, b d).
(1) V_a is affine in the bits h2(a, d2) (d2 in D1) with all other bits fixed, and the coefficient matrix is
    E_(d2)[c,d] = G_R[c,d] G_R[c,d2] G_R[d2,d] sum_b G_L[a,b] y[b,d2] (h3(bc) h4(bd) + h4(bc) h3(bd)),
    the triangle mask G_R[c,d] G_R[c,d2] G_R[d2,d] being a product of edge-disjoint parts (C x D2, C x D1, D1 x D2).
Exact check by direct evaluation for random instances (m = 3, 4)."""
import itertools, random, sys
rng = random.Random(1588)
def run(m):
    B = range(m); C = range(m); D1 = range(m); D2 = range(m)
    GL = [rng.random() < 0.6 for b in B]
    y = [[rng.random() < 0.5 for d2 in D1] for b in B]
    GCD2 = [[rng.random() < 0.6 for d in D2] for c in C]
    GCD1 = [[rng.random() < 0.6 for d2 in D1] for c in C]
    GD1D2 = [[rng.random() < 0.6 for d in D2] for d2 in D1]
    h = {i: {} for i in (2, 3, 4)}
    for i in (2, 3, 4):
        for d2 in D1: h[i][('a', d2)] = rng.random() < 0.5
        for b in B:
            for c in C: h[i][('bc', b, c)] = rng.random() < 0.5
            for d in D2: h[i][('bd', b, d)] = rng.random() < 0.5
    def pi3(e1, e2, e3):
        s = 0
        for sg in itertools.permutations((2, 3, 4)):
            s ^= h[sg[0]][e1] & h[sg[1]][e2] & h[sg[2]][e3]
        return s
    def V():
        M = [[0] * m for _ in C]
        for c in C:
            for d in D2:
                if not GCD2[c][d]: continue
                s = 0
                for b in B:
                    if not GL[b]: continue
                    for d2 in D1:
                        if y[b][d2] and GCD1[c][d2] and GD1D2[d2][d]:
                            s ^= pi3(('a', d2), ('bc', b, c), ('bd', b, d))
                M[c][d] = s
        return M
    bad = 0
    base_bits = dict(h[2])
    for d2 in D1: h[2][('a', d2)] = False
    V0 = V()
    for d2 in D1:
        for dd in D1: h[2][('a', dd)] = (dd == d2)
        V1 = V()
        for c in C:
            for d in D2:
                E = int(GCD2[c][d] and GCD1[c][d2] and GD1D2[d2][d]) & (sum(GL[b] & y[b][d2] & ((h[3][('bc', b, c)] & h[4][('bd', b, d)]) ^ (h[4][('bc', b, c)] & h[3][('bd', b, d)])) for b in B) & 1)
                if (V1[c][d] ^ V0[c][d]) != E: bad += 1
    # affinity: random h2 assignment
    for _ in range(5):
        w = {d2: rng.random() < 0.5 for d2 in D1}
        for d2 in D1: h[2][('a', d2)] = w[d2]
        Vw = V()
        for c in C:
            for d in D2:
                pred = V0[c][d]
                for d2 in D1:
                    if w[d2]:
                        for dd in D1: h[2][('a', dd)] = (dd == d2)
                        pred ^= V()[c][d] ^ V0[c][d]
                for d2 in D1: h[2][('a', d2)] = w[d2]
                if pred != Vw[c][d]: bad += 1
    return bad
tot = 0
for m in (3, 4):
    for _ in range(4): tot += run(m)
print('R630 row-linearity and triangle-mask coefficient: failures', tot)
