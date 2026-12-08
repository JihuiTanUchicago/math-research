"""Round 1508: C1406 (j = 1 case of C1403 via deletion injection). For (C, Q) and a maximum disjoint family F:
   B = {T : T contains some m in F and M_T = 0 on T}, G = {T : T contains no m in F and M_T != 0 on T}.
   Edges T -> T - x (x in T) with T - x in G; Hall tested by augmenting paths; if it fails, edges T -> T - x - y added.
   Also checks the Deletion Lemma: M_T = 0 on T and m = {a, b, c} inside T (any monomial) implies entry (b, c) of
   M_(T - a) is 1."""
import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1504_onD import mat, max_families


def zero_on(M, S, n):
    return all((M[x] & S) == 0 for x in range(n) if S >> x & 1)


def hall(Bs, adj):
    owner = {}

    def aug(b, seen):
        for g in adj[b]:
            if g in seen:
                continue
            seen.add(g)
            if g not in owner or aug(owner[g], seen):
                owner[g] = b
                return True
        return False
    return sum(aug(b, set()) for b in Bs)


def run(mons, Q, n, fam, lemma=True):
    fm = [sum(1 << v for v in m) for m in fam]
    Z = {}
    for T in range(1 << n):
        Z[T] = zero_on(mat(mons, Q, n, T), T, n)
    inA = lambda T: any(T & f == f for f in fm)
    B = [T for T in range(1 << n) if inA(T) and Z[T]]
    Gs = {T for T in range(1 << n) if not inA(T) and not Z[T]}
    lem = [0, 0]
    for T in (range(1 << n) if lemma else []):
        if not Z[T]:
            continue
        for (a, b, c) in mons:
            if all(T >> v & 1 for v in (a, b, c)):
                for x, y, z in ((a, b, c), (b, a, c), (c, a, b)):
                    M = mat(mons, Q, n, T & ~(1 << x))
                    lem[1] += 1
                    lem[0] += M[y] >> z & 1
    adj1 = {T: [T & ~(1 << x) for x in range(n) if T >> x & 1 and (T & ~(1 << x)) in Gs] for T in B}
    m1 = hall(B, adj1)
    m2 = m1
    if m1 < len(B):
        adj2 = {T: adj1[T] + [T & ~(1 << x) & ~(1 << y) for x in range(n) for y in range(x + 1, n) if T >> x & 1 and T >> y & 1 and (T & ~(1 << x) & ~(1 << y)) in Gs] for T in B}
        m2 = hall(B, adj2)
    return len(B), m1, m2, lem


if __name__ == "__main__":
    tests = []
    tests.append(("e3 on 4", list(itertools.combinations(range(4), 3)), [], 4))
    m = 6
    E = list(itertools.combinations(range(m), 2))
    pos = {e: i for i, e in enumerate(E)}
    tri = [tuple(sorted((pos[(a, b)], pos[(a, c)], pos[(b, c)]))) for a, b, c in itertools.combinations(range(m), 3)]
    random.seed(1508)
    for t in range(150):
        n = 8 if t < 100 else 9
        mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([2, 3, 4, 6, 8, 12]))
        Q = random.sample(list(itertools.combinations(range(n), 2)), random.choice([0, 1, 3, 6]))
        tests.append(("random", mons, Q, n))
    tot = {"cases": 0, "B": 0, "fail1": 0, "fail2": 0, "lem_ok": 0, "lem_tot": 0}
    for name, mons, Q, n in tests:
        nu, fams = max_families(mons)
        bl, m1, m2, lem = run(mons, Q, n, fams[0])
        tot["cases"] += 1
        tot["B"] += bl
        tot["fail1"] += m1 < bl
        tot["fail2"] += m2 < bl
        tot["lem_ok"] += lem[0]
        tot["lem_tot"] += lem[1]
        if name != "random":
            print("%s: |B| = %d, matched with single deletions %d" % (name, bl, m1))
    print(tot)
