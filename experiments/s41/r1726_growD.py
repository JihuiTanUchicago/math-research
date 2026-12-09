"""Round 1726 (R766): full planted difference for square waves of a matching count and of a star count at growing degree.
Matching (R749): diff = sum_j C(m, j) P_(2j) Delta^j phi(0); star (R750): diff = sum_t C(m, t) P_(t+1) Delta^t phi(0) (P_u = C(n-u,k-u)/C(n,k)).
Square wave of degree D: G(w) = 1[(w + c) mod 2D >= D], m = round(0.8 D^2), best shift c. Exact rationals; the series is cut once the tail bound
2 x^j e^x / j! (x = 2 m k^2/n^2 for matchings, 2 m k/n for stars) drops below 1e-40 rho. Check: D = 4, 8, 16 at n = 10^4, k = 16 against R749 (2.5137, 4.8341, -9.5756)."""
from fractions import Fraction
from math import comb, log, exp, lgamma
import sys

def phis(G, m, imax):
    out = []
    for i in range(imax + 1):
        r = m - i
        out.append(Fraction(sum(comb(r, t) * (1 - 2 * G[i + t]) for t in range(r + 1)), 2 ** r))
    base = out[0]
    return [x - base for x in out]

def Pfrac(n, k, u):
    # C(n-u, k-u)/C(n,k) = prod_{i<u} (k-i)/(n-i)
    p = Fraction(1)
    for i in range(u): p *= Fraction(k - i, n - i)
    return p

def series(n, k, D, m, shape):
    best = None
    x = 2 * m * k * k / n / n if shape == 'matching' else 2 * m * k / n
    jmax = 1
    while jmax < min(m, k) and log(2) + jmax * log(max(x, 1e-300)) + x - lgamma(jmax + 1) > log(1e-40) + log(k * k / n / n): jmax += 1
    jmax = max(jmax, 2)
    rho = Pfrac(n, k, 2)
    for c in range(2 * D):
        G = [1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)]
        ph = phis(G, m, min(jmax, m))
        terms = []
        for j in range(1, min(jmax, m) + 1):
            dj = sum(comb(j, i) * (-1) ** (j - i) * ph[i] for i in range(j + 1))
            u = 2 * j if shape == 'matching' else j + 1
            if u > k: break
            terms.append(comb(m, j) * Pfrac(n, k, u) * dj)
        diff = sum(terms)
        if best is None or abs(diff) > abs(best[0]): best = (diff, terms[0])
    diff, first = best
    return float(diff / rho), float(diff / first) if first != 0 else float('nan'), jmax

def main():
    for D, ref in ((4, 2.5137), (8, 4.8341), (16, -9.5756)):
        v, r, _ = series(10 ** 4, 16, D, round(0.8 * D * D), 'matching')
        print('check n=1e4 k=16 D=%d: diff/rho %.4f (R749: %.4f)' % (D, v, ref), flush=True)
    for n in (10 ** 6, 10 ** 8):
        for delta in (0.25, 0.4, 0.45):
            k = round(n ** delta)
            for shape, Ds in (('matching', (2, 4, 8, 16, 32, 64)), ('star', (2, 4, 8, 16, 32))):
                for D in Ds:
                    m = round(0.8 * D * D)
                    if shape == 'matching' and 2 * m > n: continue
                    v, r, jmax = series(n, k, D, m, shape)
                    print('n=%.0e delta=%.2f k=%d %s D=%d m=%d: Adv/(rho D) = %.4f, full/first = %.10f (terms used %d)' % (n, delta, k, shape, D, m, abs(v) / D, r, jmax), flush=True)

if __name__ == '__main__':
    main()
