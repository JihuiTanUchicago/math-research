"""Round 1506: pivot selection for C1405. For each pivot monomial of a maximum disjoint family, features:
   m2 = number of other monomials meeting piv in 2 vertices, m1 = in exactly 1 vertex, q3 = Q-edges inside piv,
   z = weighted probability (s = 0.25) that the increment X - X' is 0, surplus = probability of increment >= 2.
   Tests candidate rules (lexicographic minimizers) for C1405 on random (C, Q) with n = 8, 9."""
import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1504_onD import mat, rk, max_families


def analyse(mons, Q, n, piv_t):
    i, j, k = piv_t
    piv = (1 << i) | (1 << j) | (1 << k)
    rest = [x for x in range(n) if not piv >> x & 1]
    pairs = []
    for sub in range(1 << len(rest)):
        Tp = sum(1 << rest[t] for t in range(len(rest)) if sub >> t & 1)
        T = Tp | piv
        M = mat(mons, Q, n, T)
        pairs.append((bin(Tp).count('1'), rk(M, T, n) // 2, rk(M, Tp, n) // 2))
    m = len(rest)
    ok = True
    for st in range(1, 11):
        s = 0.05 * st
        PX = [0.0] * (n + 3)
        PXp = [0.0] * (n + 3)
        for sz, X, Xp in pairs:
            w = s ** sz * (1 - s) ** (m - sz)
            PX[X] += w
            PXp[Xp] += w
        for jj in range(1, n + 1):
            if sum(PX[jj:]) < sum(PXp[jj - 1:]) - 1e-12:
                ok = False
    s = 0.25
    z = sum(s ** sz * (1 - s) ** (m - sz) for sz, X, Xp in pairs if X == Xp)
    sur = sum(s ** sz * (1 - s) ** (m - sz) for sz, X, Xp in pairs if X >= Xp + 2)
    m2 = sum(1 for o in mons if o != piv_t and len(set(o) & set(piv_t)) == 2)
    m1 = sum(1 for o in mons if len(set(o) & set(piv_t)) == 1)
    q3 = sum(1 for e in Q if set(e) <= set(piv_t))
    return ok, dict(m2=m2, m1=m1, q3=q3, z=z, zs=z - sur)


if __name__ == "__main__":
    rules = {
        "min m2 then m1": lambda f: (f["m2"], f["m1"]),
        "min m1 then m2": lambda f: (f["m1"], f["m2"]),
        "min (m1 + m2)": lambda f: (f["m1"] + f["m2"],),
        "min z (incr-0 mass)": lambda f: (f["z"],),
        "min z - surplus": lambda f: (f["zs"],),
    }
    score = {r: 0 for r in rules}
    total = 0
    anyok = 0
    random.seed(1506)
    for trial in range(320):
        n = 8 if trial < 220 else 9
        mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([2, 3, 4, 6, 8]))
        allp = list(itertools.combinations(range(n), 2))
        Q = random.sample(allp, random.choice([0, 1, 3, 6, 10]))
        nu, fams = max_families(mons)
        pivots = sorted({m for f in fams for m in f})
        res = {p: analyse(mons, Q, n, p) for p in pivots}
        total += 1
        anyok += any(ok for ok, _ in res.values())
        for name, key in rules.items():
            best = min(key(f) for _, f in res.values())
            chosen = [p for p, (ok, f) in res.items() if key(f) == best]
            score[name] += all(res[p][0] for p in chosen)
    print("cubics %d; some pivot works in %d" % (total, anyok))
    for name in rules:
        print("rule %-22s: all tied minimizers satisfy C1405 in %d / %d" % (name, score[name], total))
