"""Round 1692 (R732 / F367): single-step Fourier identity for the planted-minus-null difference at p = 1/2.
For F = (-1)^f on the edge cube: E_planted F - E_null F = sum over nonempty S of hat F(S) (-1)^|S| Pr[S subset E(K)], since setting the edges of K
to 1 turns chi_S into (-1)^|S| when S is inside E(K) and averages it to 0 otherwise.
Checks: (a) the identity exactly at n = 5 (k = 2) and n = 6 (k = 3) for random f of GF(2) degree <= 3 and for the triangle-count parity;
(b) the weighted Fourier bound W(f) = sum |hat F(S)| Pr[S subset E(K)] versus |Adv(f)| for random quadratics (adversarial: the maximum of W/|Adv|)."""
import itertools, math, random
import numpy as np

def wht(v):
    a = v.astype(np.float64).copy(); h = 1
    while h < len(a):
        for i in range(0, len(a), 2 * h):
            x = a[i:i + h].copy(); y = a[i + h:i + 2 * h].copy()
            a[i:i + h] = x + y; a[i + h:i + 2 * h] = x - y
        h *= 2
    return a / len(a)

def setup(n, k):
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    Ks = [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
    return edges, m, eid, Ks

def poly_vals(monos, m):
    g = np.arange(2 ** m, dtype=np.int64); f = np.zeros(2 ** m, dtype=np.int64)
    for mo in monos: f ^= ((g & mo) == mo).astype(np.int64)
    return f

def main():
    rng = random.Random(1692)
    for n, k in ((5, 2), (6, 3)):
        edges, m, eid, Ks = setup(n, k)
        g = np.arange(2 ** m, dtype=np.int64)
        pr = np.array([sum(1 for K in Ks if (S & K) == S) / len(Ks) for S in range(2 ** m)])
        sign = np.array([(-1) ** bin(S).count('1') for S in range(2 ** m)])
        worst = 0.0; ratios = []
        tri = [sum(1 << eid[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(n), 3)]
        cases = [('triangle parity', tri)]
        for t in range(6): cases.append(('random deg<=3 #%d' % t, [rng.randrange(1, 2 ** m) for _ in range(12) if True]))
        for t in range(6):
            mon = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2) if rng.random() < 0.5]
            cases.append(('random quadratic #%d' % t, mon))
        for name, monos in cases:
            monos = [mo for mo in monos if bin(mo).count('1') <= 3]
            f = poly_vals(monos, m); F = (-1.0) ** f
            null = F.mean()
            planted = np.mean([F[g | K].mean() for K in Ks])
            Fh = wht(F)
            pred = float(np.sum(Fh[1:] * sign[1:] * pr[1:]))
            worst = max(worst, abs((planted - null) - pred))
            W = float(np.sum(np.abs(Fh[1:]) * pr[1:])); adv = abs(planted - null)
            ratios.append((name, adv, W, float(np.abs(Fh).sum())))
        print('n = %d k = %d: (a) max identity error %.2e' % (n, k, worst))
        for name, adv, W, L1 in ratios:
            print('   %-22s Adv %.4f  weighted Fourier bound W %.4f  spectral norm %.2f' % (name, adv, W, L1))

if __name__ == '__main__':
    main()
