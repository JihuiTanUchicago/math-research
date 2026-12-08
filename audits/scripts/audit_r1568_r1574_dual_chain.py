#!/usr/bin/env python3
"""Second AI audit, run 125: MILESTONE_B_FILTERS_CLAUDE.md Sections 433 to 439 (R611 to R617).
Independent checks (standard library only).  Usage: python3 audit_r1568_r1574_dual_chain.py
T1 block formula / row-block locality (433.1)
T2 ROW-BLOCK (i): exact law over U[a,.]; needs 'ad in S' in the count g (433.2)
T3 433.2 (ii): number of d with ad in S is < m/2 when q < 1/2
T4 EXP-MOMENT: exact identity (434.2), m = 2, 3, 4
T5 dual count for fixed (x, y) (434.3)
T6 one-column identity P_x = 2^(-rank N_u[R,C1]) (435.1, 436.1)
T7 HYPERCUBE (436.2)
T8 DIAG-PIVOT: full stochastic dominance (436.3)
T9 planted CYCLE-FLAT: honest polynomial expansion (437.2) and F312
"""
import random, itertools, math
from fractions import Fraction
rnd = random.Random(20261208)

def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]
        rows = [r for r in rows if r]
    return rk

def bern(p): return 1 if rnd.random() < p else 0
def mat(m, p): return [[bern(p) for _ in range(m)] for _ in range(m)]

def instance(m, p, q):
    I = dict(m=m)
    I['GL'] = mat(m, p); I['GR'] = mat(m, p)            # GL[a][b], GR[c][d]
    for nm in ('AC', 'BD', 'AD', 'BC'):
        S = mat(m, q); I['S' + nm] = S
        I['U' + nm] = [[S[i][j] & bern(.5) for j in range(m)] for i in range(m)]
        I['V' + nm] = [[S[i][j] & bern(.5) for j in range(m)] for i in range(m)]
    return I

def Fmat(I, UAD=None):
    """rows (a,c) -> a*m+c ; columns (b,d) -> bit d*m+b"""
    m = I['m']; UAD = UAD or I['UAD']; rows = []
    for a in range(m):
        for c in range(m):
            r = 0
            if I['SAC'][a][c]:
                for d in range(m):
                    for b in range(m):
                        if I['SBD'][b][d] and I['GL'][a][b] and I['GR'][c][d] and \
                           ((UAD[a][d] & I['VBC'][b][c]) ^ (I['VAD'][a][d] & I['UBC'][b][c])):
                            r |= 1 << (d * m + b)
            rows.append(r)
    return rows

def W(I, a, d):
    """W_ad = D1 V_BC^T D2 : rows c, bits b"""
    m = I['m']
    return [sum(1 << b for b in range(m) if I['SAC'][a][c] and I['GR'][c][d] and I['VBC'][b][c]
                and I['GL'][a][b] and I['SBD'][b][d]) for c in range(m)]

# ---------------------------------------------------------------- T1
def T1():
    n = 0
    for _ in range(30):
        m = rnd.choice([3, 4]); I = instance(m, .7, .8); F0 = Fmat(I)
        for a in range(m):
            for d in range(m):
                U2 = [r[:] for r in I['UAD']]; U2[a][d] ^= 1
                F1 = Fmat(I, U2); w = W(I, a, d)
                for a2 in range(m):
                    for c in range(m):
                        diff = F0[a2 * m + c] ^ F1[a2 * m + c]
                        assert diff == ((w[c] << (d * m)) if a2 == a else 0); n += 1
    print('T1 block formula / locality: %d row checks (toggle = W_ad placed in block (a,d)), no failure' % n)

# ---------------------------------------------------------------- T2
def T2():
    tot = viol_S = viol_noS = 0; worst = 0
    for _ in range(300):
        m = rnd.choice([4, 5]); I = instance(m, .7, .6); a = rnd.randrange(m)
        for r in (2, 3):
            gS = [d for d in range(m) if I['SAD'][a][d] and rank(W(I, a, d)) >= r]
            gN = [d for d in range(m) if rank(W(I, a, d)) >= r]
            if not gN: continue
            free = [d for d in range(m) if I['SAD'][a][d]]
            bad = 0
            for bits in range(1 << len(free)):
                U2 = [row[:] for row in I['UAD']]
                for j, d in enumerate(free): U2[a][d] = (bits >> j) & 1
                Fm = Fmat(I, U2)
                if 2 * rank(Fm[a * m:(a + 1) * m]) < r: bad += 1
            P = Fraction(bad, 1 << len(free)); tot += 1
            if P > Fraction(1, 2 ** len(gS)): viol_S += 1
            if P > Fraction(1, 2 ** len(gN)): viol_noS += 1
            if gS: worst = max(worst, float(P * 2 ** len(gS)))
    print('T2 ROW-BLOCK (i): %d cases; violations with g counted over d with ad in S: %d (max P*2^g = %.3f); '
          'violations if g counts all d with rank W_ad >= r: %d' % (tot, viol_S, worst, viol_noS))
    assert viol_S == 0

# ---------------------------------------------------------------- T3
def T3():
    q = 2 * math.exp(-2); m = 400; mx = 0
    for _ in range(50):
        for a in range(m): mx = max(mx, sum(bern(q) for _ in range(m)))
    print('T3 q = 2e^-2 = %.3f, m = %d: max over 20000 rows of #{d : ad in S} = %d < m/2 = %d (mean q m = %.0f)'
          % (q, m, mx, m // 2, q * m))
    assert mx < m // 2

# ---------------------------------------------------------------- T4
def in_span_reduce(basis, v):
    for b in basis:
        if v & (b & -b): v ^= b
    return v
def make_basis(vs):
    basis = []
    for v in vs:
        v = in_span_reduce(basis, v)
        if v:
            lb = v & -v
            basis = [b ^ v if b & lb else b for b in basis]; basis.append(v)
    return basis

def T4():
    res = []
    for m, reps in ((2, 12), (3, 8), (4, 2)):
        for _ in range(reps):
            I = instance(m, .7, .8)
            live = [(a, d) for a in range(m) for d in range(m) if I['SAD'][a][d]]
            # left side: exact average over u
            lhs = Fraction(0)
            for bits in range(1 << len(live)):
                U2 = [[0] * m for _ in range(m)]
                for j, (a, d) in enumerate(live): U2[a][d] = (bits >> j) & 1
                lhs += Fraction(1, 2 ** rank(Fmat(I, U2)))
            lhs /= 1 << len(live)
            # right side: for each x, conditions on y are linear
            F0 = Fmat(I, [[0] * m for _ in range(m)])
            Ws = {(a, d): W(I, a, d) for (a, d) in live}
            N = m * m; tot = 0; cnt = 0
            for x in range(1 << N):
                f = 0
                for i in range(N):
                    if (x >> i) & 1: f ^= F0[i]
                conds = []
                for (a, d) in live:
                    v = 0
                    for c in range(m):
                        if (x >> (a * m + c)) & 1: v ^= Ws[(a, d)][c]
                    conds.append(v << (d * m))
                B = make_basis(conds)
                ker = 1 << (N - len(B)); cnt += ker
                if in_span_reduce(B, f) == 0: tot += ker
            rhs = Fraction(tot, 1 << (2 * N)); upper = Fraction(cnt, 1 << (2 * N))
            assert lhs == rhs and rhs <= upper
            res.append((m, len(live), float(lhs), float(upper)))
    print('T4 EXP-MOMENT: equality E_u 2^(-rank F) = E_(x,y)(-1)^(x F0 y) 1[all ad in S] exact in %d instances '
          '(m = 2: 12, m = 3: 8, m = 4: 2); examples (m, |S_AD|, lhs, P-bound): %s'
          % (len(res), ', '.join('(%d,%d,%.4g,%.4g)' % r for r in res[-4:])))

# ---------------------------------------------------------------- T5
def T5():
    n = 0
    for _ in range(40):
        m = 3; I = instance(m, .7, .8)
        x = [[bern(.5) for c in range(m)] for a in range(m)]      # x[a][c]
        y = [[bern(.5) for b in range(m)] for d in range(m)]      # y[d][b]
        live = [(a, d) for a in range(m) for d in range(m) if I['SAD'][a][d]]
        sbc = [(b, c) for b in range(m) for c in range(m) if I['SBC'][b][c]]
        good = 0
        for bits in range(1 << len(sbc)):
            V = [[0] * m for _ in range(m)]
            for j, (b, c) in enumerate(sbc): V[b][c] = (bits >> j) & 1
            J = dict(I); J['VBC'] = V; ok = True
            for (a, d) in live:
                w = W(J, a, d); s = 0
                for c in range(m):
                    if x[a][c]:
                        s ^= bin(w[c] & sum(y[d][b] << b for b in range(m))).count('1') & 1
                if s: ok = False; break
            good += ok
        PV = Fraction(good, 1 << len(sbc))
        cntL = 0
        for bits in range(1 << len(live)):
            L = [[0] * m for _ in range(m)]
            for j, (a, d) in enumerate(live): L[a][d] = (bits >> j) & 1
            ok = True
            for (b, c) in sbc:
                s = 0
                for a in range(m):
                    pa = I['GL'][a][b] & x[a][c] & I['SAC'][a][c]
                    if not pa: continue
                    for d in range(m):
                        s ^= L[a][d] & y[d][b] & I['SBD'][b][d] & I['GR'][c][d]
                if s: ok = False; break
            cntL += ok
        assert PV == Fraction(cntL, 1 << len(live)); n += 1
    print('T5 dual count: P_V(all forms vanish) = 2^(-|S_AD|) #Lambda for %d random (instance, x, y), m = 3, exact' % n)

# ---------------------------------------------------------------- T6
def T6():
    n = 0
    for _ in range(200):
        m = rnd.choice([4, 5, 6]); p, q = .6, .7
        GL = mat(m, p); SBD = mat(m, q); SAD = mat(m, q)
        Lam = [[SAD[a][d] & bern(.5) for d in range(m)] for a in range(m)]
        y = [[bern(.5) for b in range(m)] for d in range(m)]
        u = [bern(p) for _ in range(m)]; sac = [bern(q) for _ in range(m)]; sbc = [bern(q) for _ in range(m)]
        # v_bc[a] from the definition in 435.1
        vs = []
        for b in range(m):
            if not sbc[b]: continue
            v = 0
            for a in range(m):
                t = 0
                for d in range(m): t ^= Lam[a][d] & y[d][b] & SBD[b][d] & u[d]
                if sac[a] & GL[a][b] & t: v |= 1 << a
            vs.append(v)
        cnt = sum(all(bin(xx & v).count('1') % 2 == 0 for v in vs) for xx in range(1 << m))
        # N_u = GL o (Lam D_u K), K[d][b] = y[d][b] s_bd ; restricted to R x C1
        rowsN = []
        for a in range(m):
            if not sac[a]: continue
            r = 0
            for b in range(m):
                if not sbc[b]: continue
                t = 0
                for d in range(m): t ^= Lam[a][d] & u[d] & y[d][b] & SBD[b][d]
                if GL[a][b] & t: r |= 1 << b
            rowsN.append(r)
        assert Fraction(cnt, 1 << m) == Fraction(1, 2 ** rank(rowsN)); n += 1
    print('T6 one column: P_x(conditions of column c) = 2^(-rank N_u[R,C1]) in %d instances (m = 4..6)' % n)

# ---------------------------------------------------------------- T7
def T7():
    pairs = 0; worst = 0
    for _ in range(80):
        m = 6; k = 4; t = rnd.choice([1, 2])
        X = [rnd.getrandbits(k) for _ in range(k)] if rnd.random() < .5 else [0] * k
        E = [[rnd.getrandbits(k) & rnd.getrandbits(k) for _ in range(k)] for _ in range(m)]
        def comb(w, base):
            rows = base[:]
            for d in range(m):
                if (w >> d) & 1: rows = [r ^ e for r, e in zip(rows, E[d])]
            return rows
        B = [w for w in range(1 << m) if rank(comb(w, X)) < t]
        L = set(w for w in range(1 << m) if rank(comb(w, [0] * k)) < 2 * t)
        for u in B:
            for u1 in B:
                assert (u ^ u1) in L; pairs += 1
        for p in (.135, .5, .8):
            PB = sum(p ** bin(w).count('1') * (1 - p) ** (m - bin(w).count('1')) for w in B)
            bound = len(L) * max(p, 1 - p) ** m
            assert PB <= bound + 1e-12
            if B: worst = max(worst, PB / bound)
    print('T7 HYPERCUBE: %d pairs (u, u1) in B with u + u1 in L; P_p(B) <= |L| max(p,1-p)^m for p = 0.135, 0.5, 0.8 '
          '(max ratio %.3f)' % (pairs, worst))

# ---------------------------------------------------------------- T8
def T8():
    n = 0; worst = 1e9
    for _ in range(60):
        t = rnd.choice([2, 3, 4]); size = t + rnd.choice([0, 1]) if t < 4 else 4
        pi = list(range(size)); rnd.shuffle(pi)
        Q = [[bern(.5) for _ in range(size)] for _ in range(size)]
        for i in range(t): Q[i][pi[i]] = 1
        supp = [(i, j) for i in range(size) for j in range(size) if Q[i][j]]
        if len(supp) > 14: continue
        for p in (.2, .5, .8):
            dist = [0.0] * (size + 1)
            for bits in range(1 << len(supp)):
                rows = [0] * size; w = 1.0
                for j, (i, jj) in enumerate(supp):
                    if (bits >> j) & 1: rows[i] |= 1 << jj; w *= p
                    else: w *= 1 - p
                dist[rank(rows)] += w
            mu = min(p, 1 - p)
            for kk in range(1, t + 1):
                tail = sum(dist[kk:])
                btail = sum(math.comb(t, j) * mu ** j * (1 - mu) ** (t - j) for j in range(kk, t + 1))
                assert tail >= btail - 1e-12; worst = min(worst, tail - btail)
            n += 1
    print('T8 DIAG-PIVOT: P(rank(G o Q) >= k) >= P(Bin(t, min(p,1-p)) >= k) for all k in %d cases '
          '(t = 2..4, p = 0.2, 0.5, 0.8; min slack %.2e)' % (n, worst))

# ---------------------------------------------------------------- T9
def D(poly, h):
    """derivative D_h f = f(x + h) + f(x); poly = set of frozenset monomials (F2)"""
    out = set()
    for mu in poly:
        inter = [z for z in mu if z in h]
        for r in range(1, len(inter) + 1):
            for T in itertools.combinations(inter, r):
                out ^= {mu - frozenset(T)}
    return out

def T9():
    entries = 0; partial_bad = 0; partial_tot = 0
    for trial in range(12):
        m = 3; p, q = .6, .8
        # vertices: ('A',i), ('B',i), ('C',i), ('D',i)
        parts = {P: [(P, i) for i in range(m)] for P in 'ABCD'}
        Lv = parts['A'] + parts['B']; Rv = parts['C'] + parts['D']
        K = set()
        for P in 'ABCD':
            if rnd.random() < .6: K.add((P, rnd.randrange(m)))
        if not K: K.add(('A', 0)); K.add(('C', 0))
        def inner(side):
            g = {}
            for x1, x2 in itertools.combinations(side, 2):
                g[frozenset((x1, x2))] = 1 if (x1 in K and x2 in K) else bern(p)
            return g
        gL = inner(Lv); gR = inner(Rv)
        free = [(x, yv) for x in Lv for yv in Rv if not (x in K and yv in K)]
        # planted polynomial in the free cross edges (cross edges inside K set to 1)
        poly = set()
        for quad in itertools.combinations(Lv + Rv, 4):
            mon = set(); coef = 1
            for e in itertools.combinations(quad, 2):
                x1, x2 = e
                if (x1 in Lv) == (x2 in Lv):
                    coef &= (gL if x1 in Lv else gR)[frozenset(e)]
                else:
                    ee = (x1, x2) if x1 in Lv else (x2, x1)
                    if not (ee[0] in K and ee[1] in K): mon.add(ee)
            if coef: poly ^= {frozenset(mon)}
        S1 = set(e for e in free if bern(q))
        h1 = set(e for e in S1 if bern(.5)); h2 = set(e for e in S1 if bern(.5))
        quad_part = set(mu for mu in D(D(poly, h1), h2) if len(mu) == 2)
        def Mentry(e, f): return 1 if (e in S1 and f in S1 and frozenset((e, f)) in quad_part) else 0
        def null_formula(a, b, c, d):
            s = lambda e: 1 if e in S1 else 0
            Uf = lambda e: 1 if e in h1 else 0
            Vf = lambda e: 1 if e in h2 else 0
            return s((a, c)) & s((b, d)) & gL[frozenset((a, b))] & gR[frozenset((c, d))] & \
                   ((Uf((a, d)) & Vf((b, c))) ^ (Vf((a, d)) & Uf((b, c))))
        for a in parts['A']:
            for c in parts['C']:
                for b in parts['B']:
                    for d in parts['D']:
                        if (a in K and c in K) or (b in K and d in K): continue   # not free variables
                        val = Mentry((a, c), (b, d))
                        touches = any(v in K for v in (a, b, c, d))
                        if not touches:
                            assert val == null_formula(a, b, c, d); entries += 1
                        elif not ((a in K and d in K) or (b in K and c in K)):
                            # all four cross edges free but some vertex in K: G_L or G_R forced to 1?
                            partial_tot += 1
                            forced = (a in K and b in K) or (c in K and d in K)
                            assert val == null_formula(a, b, c, d)   # formula still holds with planted gL, gR
                            partial_bad += forced
                        else:
                            assert val == 0                           # rectangle uses a fixed cross edge
    print('T9 planted CYCLE-FLAT by polynomial expansion (m = 3, 12 instances): %d entries with a,b,c,d outside K '
          'equal the null formula; entries with a fixed cross edge in the rectangle vanish; %d of %d other '
          'entries touching K have a forced G_L or G_R bit (F312)' % (entries, partial_bad, partial_tot))

if __name__ == '__main__':
    T1(); T2(); T3(); T4(); T5(); T6(); T7(); T8(); T9()
