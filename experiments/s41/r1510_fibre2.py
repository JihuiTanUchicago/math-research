"""Round 1510: true fibres for the j = 1 product bound. Vertices: family triples m_1, ..., m_nu (3 nu vertices) and a fixed
   set R of r further vertices, all of R in T. Random cubics containing the family monomials and random quadratic parts;
   for every pattern S on the family vertices compute Z(S) = [M_T = 0 on T], T = R + S, and compare the fibre weight
   sum_S w(S) Z(S) with (1 - s^3)^nu for s in (0, 1/2]."""
import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1504_onD import mat


def zero_on(M, S, n):
    return all((M[x] & S) == 0 for x in range(n) if S >> x & 1)


if __name__ == "__main__":
    random.seed(1510)
    worst = {}
    tested = 0
    for trial in range(4000):
        nu = random.choice([2, 2, 3])
        r = random.choice([0, 1, 2, 3])
        n = 3 * nu + r
        fam = [tuple(range(3 * l, 3 * l + 3)) for l in range(nu)]
        others = [t for t in itertools.combinations(range(n), 3) if t not in fam]
        mons = fam + random.sample(others, min(len(others), random.choice([1, 2, 4, 8, 16])))
        Q = random.sample(list(itertools.combinations(range(n), 2)), random.choice([0, 1, 3, 6]))
        Rmask = sum(1 << v for v in range(3 * nu, n))
        Z = []
        for S in range(1 << (3 * nu)):
            T = S | Rmask
            Z.append(zero_on(mat(mons, Q, n, T), T, n))
        tested += 1
        for s in (0.1, 0.25, 0.4, 0.5):
            tot = sum(s ** bin(S).count('1') * (1 - s) ** (3 * nu - bin(S).count('1')) for S in range(1 << (3 * nu)) if Z[S])
            ratio = tot / (1 - s ** 3) ** nu
            key = (nu, s)
            if key not in worst or ratio > worst[key][0]:
                worst[key] = (ratio, mons, Q, r)
    print("fibres tested:", tested)
    for key in sorted(worst):
        print("nu = %d, s = %.2f: max fibre weight / (1 - s^3)^nu = %.4f" % (key[0], key[1], worst[key][0]))
    bad = [(k, v) for k, v in worst.items() if v[0] > 1 + 1e-12]
    if bad:
        k, v = max(bad, key=lambda kv: kv[1][0])
        print("worst violation at", k, "monomials", v[1], "Q", v[2], "r", v[3])
