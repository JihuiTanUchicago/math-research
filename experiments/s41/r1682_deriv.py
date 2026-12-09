"""Round 1682 (R723): derivative step towards H-TZ. For a degree-4 non-classical P over F2^N:
(1) the third-derivative form of the degree-3 polynomial D_h P (x -> P(x+h) - P(x)) equals T_P(h,.,.,.) (multilinear in h);
(2) bias(T_P) = E_h bias(T_P(h,.,.,.)), hence Pr_h[bias(T_(D_h P)) >= bias(T_P)/2] >= bias(T_P)/2 (Markov);
exact check at N = 4, 5 for random P (all h)."""
import itertools, random
import numpy as np
import r1661_pairint as P
from r1664_slice import form3
from r1666_basisfree import rand_poly, ev
from r1667_halving import multi4, multi3

def main():
    rng = random.Random(1682)
    for N in (4, 5):
        P.N = N; bad = 0; tot = 0; maxgap = 0.0; markov_bad = 0
        X = [[(h >> i) & 1 for i in range(N)] for h in range(2 ** N)]
        for _ in range(4):
            poly = rand_poly(N, 4, rng)
            T = P.form_of(lambda y: ev(poly, y))
            biases = []
            for h in range(2 ** N):
                T3 = form3(N, lambda y: ev(poly, y ^ h) - ev(poly, y))
                for a, b, c in itertools.product(range(N), repeat=3):
                    tot += 1
                    bad += T3[(a, b, c)] != multi4(T, [X[h], [int(i == a) for i in range(N)], [int(i == b) for i in range(N)], [int(i == c) for i in range(N)]], N)
                # bias of the 3-form T3: Pr_{y,z}[T3(y,z,.) = 0]
                z = 0
                for y in range(2 ** N):
                    for w in range(2 ** N):
                        if all(multi3(T3, [X[y], X[w], [int(i == c) for i in range(N)]], N) == 0 for c in range(N)): z += 1
                biases.append(z / 4 ** N)
            # bias(T): Pr_{h1,h2,h3}[T(h1,h2,h3,.) = 0]
            zz = 0
            for h1 in range(2 ** N):
                for h2 in range(2 ** N):
                    for h3 in range(2 ** N):
                        if all(multi4(T, [X[h1], X[h2], X[h3], [int(i == d) for i in range(N)]], N) == 0 for d in range(N)): zz += 1
            bT = zz / 8 ** N
            maxgap = max(maxgap, abs(bT - float(np.mean(biases))))
            frac = sum(1 for b in biases if b >= bT / 2) / len(biases)
            markov_bad += frac < bT / 2
        print('N = %d: (1) mismatches %d of %d; (2) max |bias(T_P) - E_h bias(T_(D_h P))| = %.2e; Markov violations %d' % (N, bad, tot, maxgap, markov_bad))

if __name__ == '__main__':
    main()
