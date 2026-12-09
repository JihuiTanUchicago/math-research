"""Round 1686 (R726, Step 4): Fourier expansion over a factor of non-classical polynomials, exact at N = 5.
Q1, Q2: random non-classical polynomials of degree <= 3 over F2^5 (monomials x_S / 2^(j+1), |S| + j <= 3), values in (1/8)Z mod 1.
G(x) = Gamma(8 Q1(x) mod 8, 8 Q2(x) mod 8) for a random Gamma: (Z/8)^2 -> C. Claims:
 (a) G(x) = sum_{a,b in Z/8} hat Gamma(a,b) e(a Q1(x) + b Q2(x)) exactly (64 terms);
 (b) every a Q1 + b Q2 has degree <= 3 (all fifth... i.e. fourth differences vanish mod 1);
 (c) sum |hat Gamma(a,b)|^2 = E |Gamma|^2 over (Z/8)^2 (Parseval), so the number of terms with |coefficient| >= eta is at most 1/eta^2 for |Gamma| <= 1."""
import itertools, random, cmath, math
from r1666_basisfree import rand_poly, ev

def main():
    rng = random.Random(1686); N = 5
    worst = 0.0; deg_bad = 0; pars = 0.0
    for trial in range(5):
        Q1 = rand_poly(N, 3, rng); Q2 = rand_poly(N, 3, rng)
        Gam = {(u, v): cmath.exp(2j * math.pi * rng.random()) * rng.random() for u in range(8) for v in range(8)}
        hat = {}
        for a in range(8):
            for b in range(8):
                hat[(a, b)] = sum(Gam[(u, v)] * cmath.exp(-2j * math.pi * (a * u + b * v) / 8) for u in range(8) for v in range(8)) / 64
        for x in range(2 ** N):
            q1 = ev(Q1, x) % 1.0; q2 = ev(Q2, x) % 1.0
            u = round(8 * q1) % 8; v = round(8 * q2) % 8
            lhs = Gam[(u, v)]
            rhs = sum(hat[(a, b)] * cmath.exp(2j * math.pi * (a * q1 + b * q2)) for a in range(8) for b in range(8))
            worst = max(worst, abs(lhs - rhs))
        for a in range(8):
            for b in range(8):
                f = lambda y: a * ev(Q1, y) + b * ev(Q2, y)
                for x in range(2 ** N):
                    for hs in itertools.combinations(range(2 ** N), 4):
                        if rng.random() > 0.002: continue
                        s = 0.0
                        for eps in range(16):
                            y = x
                            for t in range(4):
                                if eps >> t & 1: y ^= hs[t]
                            s += f(y) * (-1) ** bin(eps).count('1')
                        if abs((s % 1.0) - round(s % 1.0)) > 1e-9 or round(s % 1.0) % 1 != 0: deg_bad += 1
        pars = max(pars, abs(sum(abs(h) ** 2 for h in hat.values()) - sum(abs(g) ** 2 for g in Gam.values()) / 64))
    print('(a) max |G - Fourier expansion| = %.2e over 5 factors and all x' % worst)
    print('(b) sampled fourth differences of a Q1 + b Q2 not integral: %d' % deg_bad)
    print('(c) max Parseval defect = %.2e' % pars)

if __name__ == '__main__':
    main()
