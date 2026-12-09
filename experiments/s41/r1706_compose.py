"""Round 1706 (R746): read-once composition lemma for level-1 Fourier coefficients.
h(y) = G(g_1(y^1), ..., g_m(y^m)) with disjoint blocks, all functions plus-minus one valued, mu_j = E g_j.
Lemma: for a variable i of block j, hat h(e_i) = hat g_j(e_i) * E[G(u) (u_j - mu_j)] / (1 - mu_j^2), u_j independent with means mu_j.
Balanced inner functions: hat h(e_i) = hat g_j(e_i) hat G(e_j). Exact brute-force checks, F2 degrees via the Moebius transform."""
import itertools
import numpy as np
from fractions import Fraction

def table(fun, n):
    return np.array([fun([(x >> i) & 1 for i in range(n)]) for x in range(2 ** n)], dtype=np.int64)  # 0/1 values

def deg(t):
    a = t.copy() % 2; n = len(a).bit_length() - 1
    for i in range(n):
        for x in range(len(a)):
            if (x >> i) & 1: a[x] ^= a[x ^ (1 << i)]
    return max((bin(x).count('1') for x in range(len(a)) if a[x]), default=0)

def level1(t):
    n = len(t).bit_length() - 1; F = 1 - 2 * t
    return [Fraction(int(sum(F[x] * (1 - 2 * ((x >> i) & 1)) for x in range(len(t)))), len(t)) for i in range(n)]

def maj(b): return 1 if sum(b) >= 2 else 0
def and2(b): return b[0] & b[1]
def sq4(b):  # square wave D = 4 on len(b) inputs, shift chosen as in R741 for m = 4: 1[(w + 2) mod 8 >= 4]
    return 1 if (sum(b) + 2) % 8 >= 4 else 0

def compose(G, inners):
    sizes = [s for _, s in inners]; n = sum(sizes)
    def h(y):
        outs, p = [], 0
        for g, s in inners: outs.append(g(y[p:p + s])); p += s
        return G(outs)
    return h, n

def predicted(G, inners):
    m = len(inners); pred = []
    mus = []; l1s = []
    for g, s in inners:
        t = table(g, s); F = 1 - 2 * t; mus.append(Fraction(int(F.sum()), len(F))); l1s.append(level1(t))
    for j in range(m):
        num = Fraction(0)
        for u in itertools.product([1, -1], repeat=m):
            pr = Fraction(1)
            for jj in range(m): pr *= (1 + mus[jj]) / 2 if u[jj] == 1 else (1 - mus[jj]) / 2
            Gv = 1 - 2 * G([0 if v == 1 else 1 for v in u])
            num += pr * Gv * (u[j] - mus[j])
        coef = num / (1 - mus[j] ** 2)
        pred += [c * coef for c in l1s[j]]
    return pred

def main():
    tests = [('MAJ3 chain MAJ3(x, x, MAJ3)', maj, [((lambda b: b[0]), 1), ((lambda b: b[0]), 1), (maj, 3)]),
             ('MAJ3 of MAJ3', maj, [(maj, 3)] * 3),
             ('MAJ3 of AND2 (unbalanced inner)', maj, [(and2, 2)] * 3),
             ('square wave D=4 on 4 inputs, each MAJ3', sq4, [(maj, 3)] * 4),
             ('MAJ3 of (AND2, MAJ3, x)', maj, [(and2, 2), (maj, 3), ((lambda b: b[0]), 1)])]
    for name, G, inners in tests:
        h, n = compose(G, inners); t = table(h, n)
        obs = level1(t); pred = predicted(G, inners)
        ok = all(a == b for a, b in zip(obs, pred))
        print('%-42s n=%2d deg=%d  level-1 sum %s  (lemma exact: %s)' % (name, n, deg(t), str(sum(obs)), ok))
    # formula-only extrapolation: square wave D = 4 on 13 inputs (level-1 sum 2.5137 in R742) with MAJ3 inputs
    print('square wave D=4 on 13 MAJ3 inputs: level-1 sum = 2.5137 * 1.5 = %.4f, F2 degree <= 8; R742 square wave at D = 8: 4.8341' % (2.5137 * 1.5))

if __name__ == '__main__':
    main()
