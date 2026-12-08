#!/usr/bin/env python3
"""Second AI audit, run 121, unit 2: Sections 406 to 411 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R584 RANK-DELETION / LOCAL, R585 AVG-DELETION, R586 SPLIT-PIVOT / XOR-AMPLIFY, R588 BIAS-COMPARE, R589 DIRECT-NULL).
Exact enumeration on n = 5 vertices (N = 10 edge coordinates).  Standard library only.
Run: python3 audits/scripts/audit_r1541_r1546_deletion.py
"""
import itertools, math, random
random.seed(1541)
P = math.exp(-2); Q = 2 * P
n = 5
EDGES = list(itertools.combinations(range(n), 2)); N = len(EDGES); EID = {e: i for i, e in enumerate(EDGES)}

def rank(rows):
    basis = []
    for v in rows:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def slices(monos):
    """C[g] = list of N row bitmasks: C_g(e, f) = [efg is a monomial]."""
    C = [[0] * N for _ in range(N)]
    for mo in monos:
        a, b, c = mo
        for g, e, f in ((a, b, c), (b, a, c), (c, a, b)):
            C[g][e] ^= 1 << f; C[g][f] ^= 1 << e
    return C

def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0: break
        s = (s - 1) & mask

def M_rows(C, h, rows_mask):
    out = []
    for e in range(N):
        if rows_mask >> e & 1:
            r = 0
            for g in range(N):
                if h >> g & 1: r ^= C[g][e]
            out.append(r & rows_mask)
    return out

def functional(C, dirmask=(1 << N) - 1, delmask=0, power=0.5):
    """E_S E_(h uniform subset of S & dirmask) 2^(-power * rank M_h[S - delmask, S - delmask])."""
    tot = 0.0
    for S in range(1 << N):
        w = Q ** bin(S).count('1') * (1 - Q) ** (N - bin(S).count('1'))
        D = S & dirmask; R = S & ~delmask
        acc = 0.0; cnt = 0
        for h in subsets(D):
            acc += 2.0 ** (-power * rank(M_rows(C, h, R))); cnt += 1
        tot += w * acc / cnt
    return tot

def bias(monos, lower, forced=0):
    """E (-1)^P under the p-biased measure with the coordinates of `forced` set to 1."""
    tot = 0.0
    for x in range(1 << N):
        if x & forced != forced: continue
        free = bin(x & ~forced).count('1')
        w = P ** free * (1 - P) ** (N - bin(forced).count('1') - free)
        v = 0
        for mo in monos:
            if all(x >> c & 1 for c in mo): v ^= 1
        for mo in lower:
            if all(x >> c & 1 for c in mo): v ^= 1
        tot += w * (-1) ** v
    return tot

def Kmask(K):
    m = 0
    for e in itertools.combinations(sorted(K), 2): m |= 1 << EID[e]
    return m

def cubics():
    tri = [tuple(sorted((EID[(a, b)], EID[(a, c)], EID[(b, c)]))) for a, b, c in itertools.combinations(range(n), 3)]
    yield "triangle parity", tri, []
    allm = list(itertools.combinations(range(N), 3))
    for dens in (8, 20, 40):
        mon = random.sample(allm, dens)
        low = random.sample(list(itertools.combinations(range(N), 2)), 5) + [(random.randrange(N),)]
        yield "random cubic, %d monomials" % dens, mon, low

def B1():
    print("B1 RANK-DELETION / AVG-DELETION / SPARSE-VDC, exact, n = 5:")
    for name, mon, low in cubics():
        C = slices(mon)
        F0 = functional(C)
        b0 = bias(mon, low)
        assert b0 * b0 <= F0 + 1e-12
        deg = [sum(1 for m in mon if g in m) for g in range(N)]
        for K in ((0, 1), (0, 1, 2), (1, 2, 3, 4)):
            km = Kmask(K); ck = bin(km).count('1')
            # planted functional: S' = S - E(K), h' uniform in S'; monomials meeting E(K) are not cubic any more
            monK = [m for m in mon if not any(km >> c & 1 for c in m)]
            CK = slices(monK)
            FK = functional(CK, dirmask=~km & ((1 << N) - 1), delmask=km)
            # the same through the author's description: directions avoid E(K), rows S - E(K), slices of P itself
            FK2 = functional(C, dirmask=~km & ((1 << N) - 1), delmask=km)
            assert abs(FK - FK2) < 1e-12
            PhiDK = functional(C, dirmask=~km & ((1 << N) - 1))
            PhiDK1 = functional(C, dirmask=~km & ((1 << N) - 1), power=1.0)
            LK = sum(2 + 2 * deg[g] for g in range(N) if km >> g & 1)
            bK = bias(mon, low, forced=km)
            r1 = FK / (2 ** (LK / 2) * F0)
            r2 = FK / ((1 + 3 * Q) ** (ck / 2) * PhiDK ** 0.5)
            r2b = FK / ((1 + 3 * Q) ** (ck / 2) * PhiDK1 ** 0.5)
            assert r1 <= 1 + 1e-12 and r2 <= 1 + 1e-12 and r2b <= 1 + 1e-12 and bK * bK <= FK + 1e-12
            assert abs(bK) <= (1 + 3 * Q) ** (ck / 4) * PhiDK ** 0.25 + 1e-12
            print("   %-28s k=%d  null %.4f planted %.4f Phi(D_K) %.4f | planted/RANK-DEL bound %.2e, planted/AVG-DEL bound %.3f | bias^2 %.4f / %.4f"
                  % (name, len(K), F0, FK, PhiDK, r1, r2, b0 * b0, bK * bK))

def B2():
    """SPLIT-PIVOT exact: |bias_p P|^2 <= Psi; and Corollary 3.3 (MIXED-PIVOT) for the fixed matrices."""
    q1 = q2 = P; qp = q2 / (1 - q1); base = 1 - qp * qp / 2
    worst = 0.0; worst_mp = 0.0
    for name, mon, low in cubics():
        C = slices(mon)
        Psi = 0.0
        for S1 in range(1 << N):
            w = q1 ** bin(S1).count('1') * (1 - q1) ** (N - bin(S1).count('1'))
            T = ~S1 & ((1 << N) - 1)
            acc = 0.0; cnt = 0
            for h in subsets(S1):
                acc += base ** (rank(M_rows(C, h, T)) / 2); cnt += 1
            Psi += w * acc / cnt
        b = bias(mon, low)
        worst = max(worst, b * b / Psi)
        assert b * b <= Psi + 1e-12
        # MIXED-PIVOT consequence for a few fixed (S1, h)
        for _ in range(6):
            S1 = random.getrandbits(N) & random.getrandbits(N); T = ~S1 & ((1 << N) - 1)
            h = random.getrandbits(N) & S1
            rows = {e: 0 for e in range(N)}
            for g in range(N):
                if h >> g & 1:
                    for e in range(N): rows[e] ^= C[g][e]
            rA = rank([rows[e] & T for e in range(N) if T >> e & 1])
            lhs = 0.0
            for S2 in subsets(T):
                w = qp ** bin(S2).count('1') * (1 - qp) ** (bin(T).count('1') - bin(S2).count('1'))
                lhs += w * 2.0 ** (-rank([rows[e] & S2 for e in range(N) if S2 >> e & 1]) / 2)
            assert lhs <= base ** (rA / 2) + 1e-12
            worst_mp = max(worst_mp, lhs / base ** (rA / 2))
        print("   %-28s |bias_p P|^2 = %.4f <= Psi = %.4f" % (name, b * b, Psi))
    print("B2 SPLIT-PIVOT: max bias^2/Psi = %.3f; Corollary 3.3 on 24 fixed matrices: max ratio %.3f; q' = %.4f, base = %.5f, p/2 = %.4f"
          % (worst, worst_mp, qp, base, P / 2))

def B3():
    """LOCAL exact: P depends only on W; adv = |E_planted (-1)^P - E_null (-1)^P| / 2 <= P(E(K) meets W) <= |W| C(k,2)/N."""
    worst = 0.0
    for k in (2, 3):
        Ks = list(itertools.combinations(range(n), k))
        for _ in range(6):
            W = random.sample(range(N), random.randint(1, 4)); wm = sum(1 << c for c in W)
            mon = [m for m in itertools.combinations(W, 3)] if len(W) >= 3 and random.random() < 0.7 else []
            mon = [m for m in mon if random.random() < 0.7]
            low = [m for r in (1, 2) for m in itertools.combinations(W, r) if random.random() < 0.6]
            b0 = bias(mon, low)
            bp = sum(bias(mon, low, forced=Kmask(K)) for K in Ks) / len(Ks)
            adv = abs(bp - b0) / 2
            hit = sum(1 for K in Ks if Kmask(K) & wm) / len(Ks)
            assert adv <= hit + 1e-12 and hit <= len(W) * math.comb(k, 2) / N + 1e-12
            worst = max(worst, adv / hit)
    print("B3 LOCAL: 12 cases, max adv / P(E(K) meets W) = %.3f" % worst)

def B4():
    """BIAS-COMPARE identity: E_u 2^(-rank M_u[T,T]) = E_(x,y in F2^T) lambda^|w(x,y)|, u ~ Bernoulli(rho)^D."""
    worst = 0.0
    for name, mon, low in cubics():
        C = slices(mon)
        for _ in range(2):
            D = random.getrandbits(N) | 1; T = random.sample(range(N), 5); tm = sum(1 << c for c in T)
            rho = random.choice([0.0677, 0.25, 0.4]); lam = 1 - 2 * rho
            lhs = 0.0
            for u in subsets(D):
                w = rho ** bin(u).count('1') * (1 - rho) ** (bin(D).count('1') - bin(u).count('1'))
                lhs += w * 2.0 ** (-rank(M_rows(C, u, tm)))
            rhs = 0.0
            for x in subsets(tm):
                for y in subsets(tm):
                    wt = 0
                    for g in range(N):
                        if D >> g & 1:
                            s = 0
                            for e in range(N):
                                if x >> e & 1: s ^= bin(C[g][e] & y).count('1') & 1
                            wt += s
                    rhs += lam ** wt
            rhs /= 4 ** 5
            worst = max(worst, abs(lhs - rhs))
    assert worst < 1e-12
    # a subspace all of whose vectors have weight <= m has dimension <= 2m
    bad = 0
    for _ in range(3000):
        d = random.randint(1, 4); gens = [random.getrandbits(8) for _ in range(d)]
        V = {0}
        for g in gens: V |= {v ^ g for v in V}
        dim = len(V).bit_length() - 1; m = max(bin(v).count('1') for v in V)
        supp = 0
        for v in V: supp |= v
        assert sum(bin(v).count('1') for v in V) * 2 == bin(supp).count('1') * len(V)
        bad += dim > 2 * m
    print("B4 BIAS-COMPARE: identity Lambda_rho = E lambda^|w| holds (max error %.1e, 8 cases); average weight = |supp V|/2 and dim <= 2 max weight on 3000 random subspaces (violations %d)" % (worst, bad))

def B5():
    q = Q
    print("B5 constants: (1+3q)^(3/2) = %.2f, (1+3q)^3 = %.2f; L_K/2 for triangle parity (n,k) = (16,3), (20,4), (24,4): %d, %d, %d"
          % ((1 + 3 * q) ** 1.5, (1 + 3 * q) ** 3, 3 * 15, 6 * 19, 6 * 23))
    # E 4^Bin(m, q) = (1 + 3q)^m
    m = 6
    assert abs(sum(math.comb(m, i) * q ** i * (1 - q) ** (m - i) * 4 ** i for i in range(m + 1)) - (1 + 3 * q) ** m) < 1e-12
    # 411.2: 0.88^R against the table
    tab = {1: 0.8634, 2: 0.7384, 4: 0.5414, 8: 0.3129, 16: 0.1294}
    print("   411.2: table^(1/R) = " + ", ".join("%.3f" % (v ** (1.0 / R)) for R, v in tab.items()))

if __name__ == "__main__":
    B5(); B3(); B4(); B2(); B1()
