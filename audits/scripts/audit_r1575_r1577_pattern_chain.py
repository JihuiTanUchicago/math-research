#!/usr/bin/env python3
"""Second AI audit, run 126: Sections 440 to 442 of MILESTONE_B_FILTERS_CLAUDE.md
(R618 MASKED-RANDOM-RANK and G_L-Markov, R619 LIGHT-SUBSPACE, R620 BILINEAR-LIGHT).
Standard library only. Rows of F2 matrices are int bitmasks."""
import itertools, random, math
random.seed(126)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v == 0: continue
        r += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]
    return r

def H2(x):
    return 0.0 if x <= 0 or x >= 1 else -x*math.log2(x)-(1-x)*math.log2(1-x)

def wt(v): return bin(v).count("1")

# ---------------- T1: MASKED-RANDOM-RANK (440.1), exact ----------------
def T1():
    cases = nontriv = fails = 0; bad_big_t = 0
    for trial in range(120):
        nr, nc = random.randint(2, 4), random.randint(2, 4)
        Q = [sum(1 << j for j in range(nc) if random.random() < 0.75) for _ in range(nr)]
        supp = [(i, j) for i in range(nr) for j in range(nc) if Q[i] >> j & 1]
        if len(supp) > 13: continue
        for p in (math.exp(-2), 0.3, 0.5, 0.7):
            dist = {}  # rank -> prob
            for bits in itertools.product((0, 1), repeat=len(supp)):
                M = [0]*nr; pr = 1.0
                for (i, j), b in zip(supp, bits):
                    if b: M[i] |= 1 << j; pr *= p
                    else: pr *= 1-p
                k = rank(M); dist[k] = dist.get(k, 0)+pr
            mx = max(p, 1-p)
            for w in range(1, nc+1):
                r = sum(1 for q in Q if wt(q) >= w)
                if r == 0: continue
                for t in range(1, nr+2):
                    lhs = sum(v for k, v in dist.items() if k < t)
                    base = 2**(t-1)*mx**w
                    rhs = 2**r*base**(r-t+1)
                    if t <= r+1:
                        cases += 1
                        if rhs < 1: nontriv += 1
                        if lhs > rhs+1e-12: fails += 1
                    else:
                        if lhs > rhs+1e-12: bad_big_t += 1
    print("T1 MASKED-RANDOM-RANK: cases (t <= r+1) %d, nontrivial %d, failures %d; "
          "failures of the formula for t > r+1: %d" % (cases, nontriv, fails, bad_big_t))
    assert fails == 0

# ---------------- T2: LIGHT-SUBSPACE (441.4) ----------------
def has_echelon_order(vs, n):
    """Is there an ordering v_1..v_D and coordinates d_i with v_i[d_i]=1, v_j[d_i]=0 for j>i ?"""
    vs = list(vs)
    if not vs: return True
    for i, v in enumerate(vs):
        rest = vs[:i]+vs[i+1:]
        o = 0
        for x in rest: o |= x
        if v & ~o:  # v has a coordinate where all the others vanish
            if has_echelon_order(rest, n): return True
    return False

def max_echelon_chain(L, n):
    best = 0
    for D in range(1, n+1):
        ok = False
        for vs in itertools.combinations(L, D):
            if rank(vs) == D and has_echelon_order(vs, n): ok = True; break
        if ok: best = D
        else: break
    return best

def T2():
    # (a) counterexample to the echelon step
    n = 7
    L = [(1 << n)-1] + [((1 << n)-1) ^ (1 << i) for i in range(n)]
    print("T2a: L = vectors of weight >= 6 in F2^7: |L| = %d, rank %d, largest echelon-ordered "
          "independent subfamily: %d (claimed: >= ceil(log2|L|) = 3)" % (len(L), rank(L), max_echelon_chain(L, n)))
    L3 = [0b111, 0b110, 0b101]
    print("T2a': L = {111,110,101}: independent %s, echelon order exists: %s"
          % (rank(L3) == 3, has_echelon_order(L3, 3)))
    # (b) repaired bound: for V of rank D (D x j), K j x s iid Bernoulli(p),
    # P(all rows of V K have weight < w0) <= Ball(w0-1)^D * max(p,1-p)^(s D)
    cases = fails = 0; worst = 0
    for trial in range(300):
        j = random.randint(2, 4); s = random.randint(1, 3)
        if j*s > 12: continue
        D = random.randint(1, j)
        while True:
            V = [random.randrange(1, 1 << j) for _ in range(D)]
            if rank(V) == D: break
        for p in (math.exp(-2), 0.3, 0.5):
            mx = max(p, 1-p)
            probs = [0.0]*(s+2)   # P(all rows weight < w0)
            for bits in itertools.product((0, 1), repeat=j*s):
                K = [0]*j; pr = 1.0
                for idx, b in enumerate(bits):
                    if b: K[idx // s] |= 1 << (idx % s); pr *= p
                    else: pr *= 1-p
                mw = 0
                for v in V:
                    row = 0
                    for d in range(j):
                        if v >> d & 1: row ^= K[d]
                    mw = max(mw, wt(row))
                for w0 in range(mw+1, s+2): probs[w0] += pr
            for w0 in range(1, s+1):
                ball = sum(math.comb(s, i) for i in range(w0))
                rhs = ball**D*mx**(s*D)
                cases += 1
                if probs[w0] > rhs+1e-12: fails += 1
                worst = max(worst, probs[w0]/rhs)
    print("T2b repaired LIGHT-SUBSPACE count: cases %d, failures %d, largest lhs/rhs %.3f" % (cases, fails, worst))
    assert fails == 0

# ---------------- T3: BILINEAR-LIGHT (442.1) ----------------
def T3():
    # (ii) one column, exact: P(weight(X k) < w0) <= Ball(w0-1) max(b,1-b)^rank X
    cases = fails = 0
    for t in range(1, 4):
        for j in range(1, 5):
            for X in itertools.product(range(1 << j), repeat=t):
                if random.random() > 0.15 and (1 << j)**t > 300: continue
                r = rank(X)
                for beta in (math.exp(-2), 0.3, 0.5):
                    d = [0.0]*(t+1)
                    for k in range(1 << j):
                        pr = beta**wt(k)*(1-beta)**(j-wt(k))
                        d[sum(wt(x & k) & 1 for x in X)] += pr
                    for w0 in range(1, t+1):
                        cases += 1
                        if sum(d[:w0]) > sum(math.comb(t, i) for i in range(w0))*(1-beta)**r+1e-12: fails += 1
    print("T3(ii) one column: cases %d, failures %d" % (cases, fails)); assert fails == 0
    # combined bound, exact enumeration, with the RANDOM-RANK prefactor 2^t:
    # P(all rows of XY have weight < w0) <= P(rank X < rho) + sum_{k >= kmin} C(s,k) (Ball(tw-1)(1-b)^rho)^k
    # where tw = column threshold, kmin = number of columns forced light by counting (i).
    cases = fails = 0; worst = 0; cnt_i = 0
    for (t, j, s) in ((2, 2, 2), (2, 3, 2), (2, 2, 3), (3, 3, 2), (2, 3, 3)):
        for (al, be) in ((0.3, 0.3), (math.exp(-2), math.exp(-2)), (0.5, 0.5)):
            # distribution over X
            Xs = {}
            for X in itertools.product(range(1 << j), repeat=t):
                pr = 1.0
                for x in X: pr *= al**wt(x)*(1-al)**(j-wt(x))
                Xs[X] = pr
            # columns of Y as j-bit vectors
            colp = [be**wt(k)*(1-be)**(j-wt(k)) for k in range(1 << j)]
            for w0 in range(1, s+1):          # rows light: weight < w0
                lhs = 0.0; lhs_given_rank = {}
                for X, pX in Xs.items():
                    # P_Y(all rows of XY light): enumerate columns
                    pl = 0.0
                    for cols in itertools.product(range(1 << j), repeat=s):
                        pr = 1.0
                        for k in cols: pr *= colp[k]
                        if all(sum(wt(x & k) & 1 for k in cols) < w0 for x in X):
                            pl += pr
                            # check counting step (i): total ones <= t (w0-1)
                            tot = sum(sum(wt(x & k) & 1 for x in X) for k in cols)
                            assert tot <= t*(w0-1); cnt_i += 1
                    lhs += pX*pl
                    lhs_given_rank.setdefault(rank(X), []).append((pX, pl))
                for tw in range(1, t+1):       # column light: weight < tw
                    # counting: #heavy columns * tw <= t (w0-1)
                    kmin = s-(t*(w0-1))//tw
                    if kmin <= 0: continue
                    ball = sum(math.comb(t, i) for i in range(tw))
                    for rho in range(1, t+1):
                        plow = sum(pX for X, pX in Xs.items() if rank(X) < rho)
                        q1 = min(1.0, ball*(1-be)**rho)
                        rhs = plow+math.comb(s, kmin)*q1**kmin
                        cases += 1
                        if lhs > rhs+1e-12: fails += 1
                        worst = max(worst, lhs/rhs)
    print("T3 combined bound (exact): cases %d, failures %d, largest lhs/rhs %.3f; counting step (i) checked on %d (X,Y)"
          % (cases, fails, worst, cnt_i))
    assert fails == 0
    # RANDOM-RANK form used in (iii): P(rank X < rho) <= 2^t (1-a)^((j-rho)(t-rho)); the form without 2^t ?
    viol = tot = 0
    for (t, j) in ((2, 2), (2, 3), (3, 3), (3, 4)):
        for al in (math.exp(-2), 0.3, 0.5):
            dist = {}
            for X in itertools.product(range(1 << j), repeat=t):
                pr = 1.0
                for x in X: pr *= al**wt(x)*(1-al)**(j-wt(x))
                dist[rank(X)] = dist.get(rank(X), 0)+pr
            for rho in range(1, t+1):
                lhs = sum(v for k, v in dist.items() if k < rho)
                assert lhs <= 2**t*(1-al)**((j-rho)*(t-rho))+1e-12
                tot += 1
                if lhs > (1-al)**((j-rho)*(t-rho))+1e-12: viol += 1
    print("T3(iii) RANDOM-RANK with prefactor 2^t: %d cases OK; without the prefactor: %d violations" % (tot, viol))

# ---------------- T4: G_L-Markov reduction (440.2) and row structure (442.2) ----------------
def T4():
    inst = 0; maxgap = 0
    for trial in range(25):
        m = 3; p = random.choice((0.3, 0.5, math.exp(-2))); q = min(1.0, 2*p)
        # Lambda (A x D), K (D x B), G_L (A x B) as lists of row bitmasks
        Lam = [sum(1 << d for d in range(m) if random.random() < q/2) for _ in range(m)]
        K = [sum(1 << b for b in range(m) if random.random() < q/2) for _ in range(m)]
        GL = [sum(1 << b for b in range(m) if random.random() < p) for _ in range(m)]
        cthr = random.choice((1, 2)); t = random.choice((1, 2))
        phi = Z = Pbad = Z1 = 0.0
        for u in range(1 << m):
            pu = p**wt(u)*(1-p)**(m-wt(u))
            # Q_u = Lam D_u K
            Qu = []
            for a in range(m):
                row = 0
                for d in range(m):
                    if (Lam[a] >> d & 1) and (u >> d & 1): row ^= K[d]
                Qu.append(row)
                # row a = x_a K[u, .] with x_a = Lam[a] restricted to u
                xa = Lam[a] & u; chk = 0
                for d in range(m):
                    if xa >> d & 1: chk ^= K[d]
                assert chk == row
            for R in range(1 << m):
                pR = q**wt(R)*(1-q)**(m-wt(R))
                for C1 in range(1 << m):
                    pC = q**wt(C1)*(1-q)**(m-wt(C1))
                    w = pu*pR*pC
                    if w == 0: continue
                    N = [(GL[a] & Qu[a] & C1) for a in range(m) if R >> a & 1]
                    rk = rank(N)
                    heavy = sum(1 for a in range(m) if R >> a & 1 and wt(Qu[a] & C1) >= cthr)
                    good = heavy >= cthr
                    phi += w*2.0**(-rk)
                    if rk < t:
                        Z += w
                        if good: Z1 += w
                    if not good: Pbad += w
        assert phi <= 2.0**(-t)+Z+1e-12 and Z <= Pbad+Z1+1e-12
        maxgap = max(maxgap, phi/(2.0**(-t)+Pbad+Z1)); inst += 1
    print("T4 G_L-Markov (440.2): phi <= 2^-t + P(bad) + Z1 in %d exact instances (m = 3), largest ratio %.3f; "
          "row a of Q_u = x_a K[u,.] in all" % (inst, maxgap))

T1(); T2(); T3(); T4()
