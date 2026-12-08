"""Round 1504: on-D branch of C1403. For cubic C plus quadratic Q (n = 8) and a pivot monomial {i, j, k} lying in a maximum
   family of disjoint monomials, test (A) the pointwise inequality rank(M_T) >= 2 + rank(M_T restricted to T - {i, j, k})
   for T containing i, j, k; (B) conditional domination given D = {i, j, k in T}: X_T >=_st 1 + Bin(nu - 1, s^3);
   (C) conditional domination given each pattern P != {i, j, k}: X_T >=_st Bin(nu - 1, s^3); s <= 1/2."""
import itertools, random, sys, io, contextlib
sys.path.insert(0, 'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1502_cubic import rank_rows, binom_tail


def mat(mons, Q, n, T):
    M = [0] * n
    for (a, b) in Q:
        if T >> a & 1 and T >> b & 1:
            M[a] ^= 1 << b
            M[b] ^= 1 << a
    for (i, j, k) in mons:
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            if T >> a & 1 and T >> b & 1 and T >> c & 1:
                M[b] ^= 1 << c
                M[c] ^= 1 << b
    return M


def rk(M, S, n):
    idx = [x for x in range(n) if S >> x & 1]
    return rank_rows([sum(1 << t for t, y in enumerate(idx) if M[x] >> y & 1) for x in idx], len(idx))


def max_families(mons):
    for k in range(len(mons), 0, -1):
        fams = [sub for sub in itertools.combinations(mons, k) if len({v for m in sub for v in m}) == 3 * k]
        if fams:
            return k, fams
    return 0, []


if __name__ == "__main__":
    random.seed(1504)
    n = 8
    statA = [0, 0]
    cases = 0
    failB = 0
    failC = 0
    okpivot = 0
    for trial in range(80):
        mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([2, 3, 4, 6]))
        allp = list(itertools.combinations(range(n), 2))
        Q = random.sample(allp, random.choice([0, 1, 3, 6]))
        nu, fams = max_families(mons)
        pivots = sorted({m for f in fams for m in f})
        data = {}
        for T in range(1 << n):
            M = mat(mons, Q, n, T)
            data[T] = (bin(T).count('1'), rk(M, T, n) // 2, M)
        best_ok = False
        for (i, j, k) in pivots:
            piv = (1 << i) | (1 << j) | (1 << k)
            okB = okC = True
            for T in range(1 << n):
                if T & piv == piv:
                    statA[1] += 1
                    M = data[T][2]
                    statA[0] += 2 * data[T][1] >= 2 + rk(M, T & ~piv, n)
            for s in [0.05 * t for t in range(1, 11)]:
                cond = {}
                for T in range(1 << n):
                    P = T & piv
                    sz, x, _ = data[T]
                    w = s ** (sz - bin(P).count('1')) * (1 - s) ** (n - 3 - (sz - bin(P).count('1')))
                    cond.setdefault(P, [0.0] * (n + 2))[x] += w
                for P, dist in cond.items():
                    tails = [sum(dist[j2:]) for j2 in range(n + 2)]
                    for j2 in range(1, nu + 1):
                        if P == piv:
                            target = binom_tail(nu - 1, s ** 3, j2 - 1) if j2 >= 1 else 1.0
                            if tails[j2] < target - 1e-12:
                                okB = False
                        else:
                            if tails[j2] < binom_tail(nu - 1, s ** 3, j2) - 1e-12:
                                okC = False
            if okB and okC:
                best_ok = True
            failB += not okB
            failC += not okC
            cases += 1
        okpivot += best_ok
    print("pointwise (A) rank(M_T) >= 2 + rank(M_T on T - pivot): holds in %d of %d (T, pivot) pairs" % tuple(statA))
    print("(pivot, cubic) cases %d: conditional domination on D fails %d, off-D pattern domination fails %d" % (cases, failB, failC))
    print("cubics with a pivot satisfying both conditional dominations: %d / 80" % okpivot)
