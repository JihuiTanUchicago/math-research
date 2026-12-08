"""Round 1509: canonical deletion map for C1406 (j = 1 case of C1403). For T in Z (M_T = 0 on T) containing family
   monomials m_l (l in L(T)), phi(T) = T minus the smallest vertex of every contained family monomial. Checks:
   (i) phi(T) contains no family monomial, (ii) M is nonzero on phi(T), (iii) phi is injective on Z cap (union A_l).
   Weight ratio ((1 - s)/s)^|L(T)| >= 1 for s <= 1/2. Test sets: unions of e3 blocks (on disjoint or overlapping 4-sets)
   plus random extra monomials and quadratic parts, n <= 10."""
import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1504_onD import mat


def zero_on(M, S, n):
    return all((M[x] & S) == 0 for x in range(n) if S >> x & 1)


def disjoint_family(mons):
    # greedy maximal disjoint family (enough for the injection argument, which only needs disjointness)
    fam, used = [], 0
    for m in mons:
        b = sum(1 << v for v in m)
        if b & used == 0:
            fam.append(m)
            used |= b
    return fam


def check(mons, Q, n, fam):
    fm = [(sum(1 << v for v in m), min(m)) for m in fam]
    Z = [zero_on(mat(mons, Q, n, T), T, n) for T in range(1 << n)]
    img = {}
    stats = {"domain": 0, "contains": 0, "zero_image": 0, "collisions": 0}
    for T in range(1 << n):
        if not Z[T]:
            continue
        L = [(b, a) for b, a in fm if T & b == b]
        if not L:
            continue
        stats["domain"] += 1
        Ts = T
        for b, a in L:
            Ts &= ~(1 << a)
        if any(Ts & b == b for b, _ in fm):
            stats["contains"] += 1
        if Z[Ts]:
            stats["zero_image"] += 1
        if Ts in img:
            stats["collisions"] += 1
        img[Ts] = T
    return stats


if __name__ == "__main__":
    random.seed(1509)
    agg = {"cases": 0, "domain": 0, "contains": 0, "zero_image": 0, "collisions": 0}
    for t in range(300):
        n = random.choice([8, 9, 10])
        blocks = random.choice([1, 2])
        mons = set()
        verts = list(range(n))
        for _ in range(blocks):
            S = random.sample(verts, 4)
            for tr in itertools.combinations(sorted(S), 3):
                mons ^= {tr}
        extra = random.choice([0, 1, 2, 4, 8])
        for tr in random.sample(list(itertools.combinations(range(n), 3)), extra):
            mons ^= {tr}
        mons = sorted(mons)
        if not mons:
            continue
        Q = random.sample(list(itertools.combinations(range(n), 2)), random.choice([0, 0, 1, 3]))
        random.shuffle(mons)
        fam = disjoint_family(mons)
        st = check(mons, Q, n, fam)
        agg["cases"] += 1
        for k in st:
            agg[k] += st[k]
    print(agg)
