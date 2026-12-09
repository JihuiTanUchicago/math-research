"""Round 1693 (R733): adversarial search for the maximal planted advantage of GF(2) polynomials of degree <= D at p = 1/2,
n = 6 and 7, k = 3, by hill climbing over monomial sets (flip one monomial of degree <= D), compared with the single-edge value
C(k,2)/C(n,2) (degree 1 optimum) and with the degree-free bound of R732."""
import itertools, math, random
import numpy as np

def setup(n, k):
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    Ks = np.array([sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)], dtype=np.int64)
    return m, Ks

def adv(f, g, Ks):
    F = 1.0 - 2.0 * f
    planted = np.mean([F[g | K].mean() for K in Ks])
    return abs(planted - F.mean())

def main():
    rng = random.Random(1693)
    for n, k, Dmax, steps in ((6, 3, 3, 400), (7, 3, 2, 150)):
        m, Ks = setup(n, k); g = np.arange(2 ** m, dtype=np.int64)
        monos = {D: [sum(1 << i for i in c) for c in itertools.combinations(range(m), D)] for D in range(1, Dmax + 1)}
        mtab = {mo: ((g & mo) == mo).astype(np.int8) for D in monos for mo in monos[D]}
        base = math.comb(k, 2) / math.comb(m and n, 2)
        for D in range(1, Dmax + 1):
            pool = [mo for d in range(1, D + 1) for mo in monos[d]]
            best = 0.0
            for start in range(4):
                cur = set(rng.sample(pool, 1 if start < 2 else min(4, len(pool))))
                f = np.zeros(2 ** m, dtype=np.int8)
                for mo in cur: f ^= mtab[mo]
                a = adv(f, g, Ks)
                for _ in range(steps):
                    mo = rng.choice(pool); f2 = f ^ mtab[mo]; a2 = adv(f2, g, Ks)
                    if a2 >= a: f, a = f2, a2
                best = max(best, a)
            W = 2 ** (math.comb(k, 2) / 2) * math.sqrt(math.comb(k, 2) / math.comb(n, 2))
            print('n = %d k = %d D = %d: best advantage found %.4f; single edge %.4f; ratio %.2f; R732 bound %.3f' % (n, k, D, best, base, best / base, W))

if __name__ == '__main__':
    main()
