"""Round 1507: (i) e3 on 4 variables (all four triples of {0,1,2,3}): C1404 fails for every pivot at j = 1, C1403 holds
   for s <= 1/2; (ii) pointwise claims on D: P(X >= 1 | D) = 1, and 'two disjoint monomials inside T imply rank >= 4',
   tested on random (C, Q)."""
import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1504_onD import mat, rk, max_families

mons = list(itertools.combinations(range(4), 3))
n = 4
for s in (0.1, 0.25, 0.5):
    pD = 0.0
    pall = 0.0
    for T in range(16):
        w = s ** bin(T).count('1') * (1 - s) ** (4 - bin(T).count('1'))
        X = rk(mat(mons, [], n, T), T, n) // 2
        if T & 7 == 7:
            pD += w * (X >= 1)
        pall += w * (X >= 1)
    print("e3 on 4 variables, s = %.2f: P(X >= 1 | D) = %.4f (C1404 needs 1); P(X >= 1) = %.5f >= s^3 = %.5f" % (s, pD / s ** 3, pall, s ** 3))
random.seed(1507)
c1 = [0, 0]
c2 = [0, 0]
for trial in range(200):
    n = 8
    mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([2, 3, 4, 6, 8]))
    Q = random.sample(list(itertools.combinations(range(n), 2)), random.choice([0, 1, 3, 6]))
    nu, fams = max_families(mons)
    for f in fams[:3]:
        a = f[0]
        pa = sum(1 << v for v in a)
        for T in range(1 << n):
            if T & pa != pa:
                continue
            X = rk(mat(mons, Q, n, T), T, n) // 2
            c1[1] += 1
            c1[0] += X >= 1
            if len(f) > 1:
                pb = sum(1 << v for v in f[1])
                if T & pb == pb:
                    c2[1] += 1
                    c2[0] += X >= 2
print("random (C, Q), n = 8: X >= 1 whenever a pivot monomial lies in T: %d of %d; X >= 2 whenever two disjoint family monomials lie in T: %d of %d" % (c1[0], c1[1], c2[0], c2[1]))
