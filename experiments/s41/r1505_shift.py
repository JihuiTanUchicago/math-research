"""Round 1505: shifted domination C1405. On D = {piv inside T}, with T' = T - piv s-random, X = rank(M_T)/2 and
   X' = rank(M_T on T')/2 (an instance of C1403 for (Q_piv, C')). C1405: P(X >= j | D) >= P(X' >= j - 1 | D) for all j,
   s <= 1/2. Since X' >=_st Bin(nu - 1, s^3) by induction (R547), C1405 implies C1404. Also reports the distribution of
   the increment X - X' (0 = bad, 1 = regular, >= 2 = surplus)."""
import itertools, random, sys, io, contextlib
sys.path.insert(0, 'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1502_cubic import rank_rows
with contextlib.redirect_stdout(io.StringIO()):
    from r1504_onD import mat, rk, max_families

if __name__ == "__main__":
    random.seed(1505)
    n = 8
    cases = 0
    fails = 0
    incr = {}
    worst = 9.0
    example = None
    cubics_ok = 0
    mindeg_ok = 0
    for trial in range(120):
        mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([2, 3, 4, 6, 8]))
        allp = list(itertools.combinations(range(n), 2))
        Q = random.sample(allp, random.choice([0, 1, 3, 6, 10]))
        nu, fams = max_families(mons)
        pivots = sorted({m for f in fams for m in f})
        anyok = False
        deg = {m: sum(1 for o in mons if o != m and set(o) & set(m)) for m in pivots}
        dmin = min(deg.values())
        minok = True
        for (i, j, k) in pivots:
            piv = (1 << i) | (1 << j) | (1 << k)
            rest = [x for x in range(n) if not piv >> x & 1]
            pairs = []
            for sub in range(1 << len(rest)):
                Tp = sum(1 << rest[t] for t in range(len(rest)) if sub >> t & 1)
                T = Tp | piv
                M = mat(mons, Q, n, T)
                X = rk(M, T, n) // 2
                Xp = rk(M, Tp, n) // 2
                pairs.append((bin(Tp).count('1'), X, Xp))
                incr[X - Xp] = incr.get(X - Xp, 0) + 1
            ok = True
            for st in range(1, 11):
                s = 0.05 * st
                m = len(rest)
                PX = [0.0] * (n + 3)
                PXp = [0.0] * (n + 3)
                for sz, X, Xp in pairs:
                    w = s ** sz * (1 - s) ** (m - sz)
                    PX[X] += w
                    PXp[Xp] += w
                for jj in range(1, n + 1):
                    a = sum(PX[jj:])
                    b = sum(PXp[jj - 1:])
                    if b > 1e-15:
                        worst = min(worst, a / b)
                    if a < b - 1e-12:
                        ok = False
                        if example is None:
                            example = (mons, Q, (i, j, k), s, jj, a, b)
            cases += 1
            fails += not ok
            anyok = anyok or ok
            if deg[(i, j, k)] == dmin and not ok:
                minok = False
        cubics_ok += anyok
        mindeg_ok += minok
    print("pivot cases %d; C1405 fails in %d; min ratio %.4f" % (cases, fails, worst))
    print("increment X - X' over all (pivot, T'): %s" % dict(sorted(incr.items())))
    print("first failure:", example)
    print("cubics with at least one pivot satisfying C1405: %d / 120" % cubics_ok)
    print("cubics where every minimum-degree pivot (fewest other monomials meeting it) satisfies C1405: %d / 120" % mindeg_ok)
