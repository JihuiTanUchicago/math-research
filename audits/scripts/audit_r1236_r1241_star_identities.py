#!/usr/bin/env python3
# Audit run 78 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 96 to 101
# (Lemma SMON R302, Lemma VB R303 corrected, Lemma SXC R304, Lemma RCH R305, r1241).
# Independent implementation, Python 3 standard library only.
#   mode exact : exact enumeration on n = 5 vertices (10 pairs): all W (1024), all K (32),
#                several monotone functions (random up-sets included), two parameter sets.
#                Checks SMON (both lines), VB derivative identities pointwise and the integral,
#                SXC (a) for two orderings, SXC (b) with MC' computed from its conditional
#                definition, E C(|S_v|, 2), RCH.
#   mode deg   : exact binomial recomputation of the single-vertex rows of r1241 (n up to 10^6)
#                and of the heuristic formula of Section 101.
# usage: python3 audit_r1236_r1241_star_identities.py exact|deg
import sys, math, random, itertools

def exact():
    n = 5
    pairs = list(itertools.combinations(range(n), 2)); NP = len(pairs)
    pid = {e: i for i, e in enumerate(pairs)}
    def pb(u, v): return 1 << pid[(min(u, v), max(u, v))]
    FULL = (1 << NP) - 1
    pc = [bin(x).count('1') for x in range(1 << NP)]
    EK = [0] * (1 << n)
    for K in range(1 << n):
        vs = [v for v in range(n) if K >> v & 1]
        for u, v in itertools.combinations(vs, 2): EK[K] |= pb(u, v)
    VF = {}  # number of vertices covered by a pair set
    def vcount(F):
        if F not in VF:
            s = set()
            for i in range(NP):
                if F >> i & 1: s.update(pairs[i])
            VF[F] = len(s)
        return VF[F]
    def deg(X, v): return sum(1 for u in range(n) if u != v and X & pb(u, v))
    def upclose(gens):
        return [1 if any(g & X == g for g in gens) else 0 for X in range(1 << NP)]
    rnd = random.Random(78)
    fns = {}
    for t in (2, 3, 4): fns['maxdeg>=%d' % t] = [1 if max(deg(X, v) for v in range(n)) >= t else 0 for X in range(1 << NP)]
    fns['mindeg>=2'] = [1 if min(deg(X, v) for v in range(n)) >= 2 else 0 for X in range(1 << NP)]
    fns['triangle'] = upclose([EK[K] for K in range(1 << n) if bin(K).count('1') == 3])
    fns['K4'] = upclose([EK[K] for K in range(1 << n) if bin(K).count('1') == 4])
    fns['edges>=5'] = [1 if pc[X] >= 5 else 0 for X in range(1 << NP)]
    fns['deg(0)>=3'] = [1 if deg(X, 0) >= 3 else 0 for X in range(1 << NP)]
    for j in range(6):
        gens = []
        for _ in range(rnd.randint(2, 9)):
            g = 0
            for i in rnd.sample(range(NP), rnd.randint(1, 5)): g |= 1 << i
            gens.append(g)
        fns['rand-upset-%d' % j] = upclose(gens)
    # a random CNF-like monotone function (AND of ORs)
    cl = [sum(1 << i for i in rnd.sample(range(NP), 3)) for _ in range(5)]
    fns['rand-cnf'] = [1 if all(X & c for c in cl) else 0 for X in range(1 << NP)]
    for name, m in fns.items():
        for X in range(1 << NP):
            for i in range(NP):
                assert m[X | 1 << i] >= m[X], name
    worst = dict(vbF=0.0, vbG=0.0, vbint=0.0, sxcb=0.0, bin=0.0, rch=0.0)
    for (a, pp) in ((0.5, 0.2), (0.3, 0.35)):
        p = pp + (1 - pp) * a * a
        PW = [pp ** pc[X] * (1 - pp) ** (NP - pc[X]) for X in range(1 << NP)]
        def PK(K, s, skip=None):
            r = 1.0
            for v in range(n):
                if v == skip: continue
                r *= s if K >> v & 1 else 1 - s
            return r
        for name, m in fns.items():
            A = [sum(PW[W] * m[W | EK[K]] for W in range(1 << NP)) for K in range(1 << n)]
            cnt = [0] * (NP + 1)
            for X in range(1 << NP): cnt[pc[X]] += m[X]
            B = [[0] * NP for _ in range(NP)]
            for i in range(NP):
                for X in range(1 << NP):
                    if not X >> i & 1: B[i][pc[X]] += m[X | 1 << i] - m[X]
            def F(s): return sum(PK(K, s) * A[K] for K in range(1 << n))
            def G(q): return sum(cnt[k] * q ** k * (1 - q) ** (NP - k) for k in range(NP + 1))
            def Inf(i, q): return sum(B[i][k] * q ** k * (1 - q) ** (NP - 1 - k) for k in range(NP))
            def Itot(q): return sum(Inf(i, q) for i in range(NP))
            def q_of(s): return pp + (1 - pp) * s * s
            def sumDelta(s):
                return sum(PK(K, s, v) * (A[K | 1 << v] - A[K]) for v in range(n) for K in range(1 << n) if not K >> v & 1)
            def integrand(s):  # Lemma VB (a), corrected form
                q = q_of(s)
                return sumDelta(s) - s * (1 - pp) * sum(Inf(pid[(min(u, v), max(u, v))], q) for v in range(n) for u in range(n) if u != v)
            def simpson(f, lo, hi, k=400):
                h = (hi - lo) / k
                return (f(lo) + f(hi) + sum((4 if j % 2 else 2) * f(lo + j * h) for j in range(1, k))) * h / 3
            lhs = F(a) - G(p)
            # ---- SMON
            L1 = L2 = 0.0
            for W in range(1 << NP):
                if m[W]: continue
                absent = FULL & ~W
                C1 = 0
                for i in range(NP):
                    if absent >> i & 1 and m[W | 1 << i]: C1 |= 1 << i
                for K in range(1 << n):
                    if EK[K] & C1 == 0 and m[W | EK[K]]: L1 += PW[W] * PK(K, a)
                Fs = absent
                while Fs:
                    if pc[Fs] >= 2 and m[W | Fs]:
                        if all(not m[W | (Fs & ~(1 << i))] for i in range(NP) if Fs >> i & 1):
                            L2 += PW[W] * a ** vcount(Fs)
                    Fs = (Fs - 1) & absent
            assert lhs <= L1 + 1e-12 and L1 <= L2 + 1e-12, (name, lhs, L1, L2)
            # ---- VB
            for s in (0.07, 0.2, a):
                h = 1e-5
                worst['vbF'] = max(worst['vbF'], abs((F(s + h) - F(s - h)) / (2 * h) - sumDelta(s)))
                q = q_of(s)
                dG = (G(q_of(s + h)) - G(q_of(s - h))) / (2 * h)
                worst['vbG'] = max(worst['vbG'], abs(dG - 2 * s * (1 - pp) * Itot(q)))
            vbint = simpson(integrand, 0.0, a)
            worst['vbint'] = max(worst['vbint'], abs(vbint - lhs))
            # ---- SXC at two rates
            for s in (0.15, a):
                q = q_of(s); CH = 0.0; MC = 0.0; EC2 = 0.0
                for v in range(n):
                    cond = {u: 0.0 for u in range(n) if u != v}
                    for K in range(1 << n):
                        if K >> v & 1: continue
                        wK = PK(K, s, v)
                        for W in range(1 << NP):
                            Y = W | EK[K]
                            S = [pb(u, v) for u in range(n) if K >> u & 1 and not W & pb(u, v)]
                            w = PW[W] * wK
                            for u in range(n):
                                if K >> u & 1 and not W & pb(u, v): cond[u] += w * (m[Y | pb(u, v)] - m[Y])
                            j = len(S); EC2 += w * j * (j - 1) / 2
                            if j < 2: continue
                            for order in (S, S[::-1]):
                                first = sum(m[Y | e] - m[Y] for e in order); ch = 0; cur = Y
                                for hh in range(j):
                                    for ii in range(hh + 1, j):
                                        ch += (m[cur | order[hh] | order[ii]] - m[cur | order[hh]]) - (m[cur | order[ii]] - m[cur])
                                    cur |= order[hh]
                                assert m[cur] - m[Y] == first + ch, (name, 'SXC (a)')
                            CH += w * ch  # last ordering; both satisfy (a)
                    for u in cond:
                        MC += s * (1 - pp) * (cond[u] / (s * (1 - pp)) - Inf(pid[(min(u, v), max(u, v))], q))
                worst['sxcb'] = max(worst['sxcb'], abs(integrand(s) - (CH + MC)))
                worst['bin'] = max(worst['bin'], abs(EC2 - n * math.comb(n - 1, 2) * s * s * (1 - pp) ** 2))
            # ---- RCH
            for d in (0.0, 0.01, 0.1):
                worst['rch'] = max(worst['rch'], abs((F(a) - G(p + d)) - (vbint - simpson(Itot, p, p + d, 100))))
            print('a=%.2f p\'=%.2f %-14s F-G=%+.6f  SMON line1=%.6f line2=%.6f  Pr_rand=%.4f' % (a, pp, name, lhs, L1, L2, G(p)), flush=True)
    print('max errors:', ', '.join('%s=%.2e' % kv for kv in worst.items()))

def deg():
    def logpmf(M, k, q): return math.lgamma(M + 1) - math.lgamma(k + 1) - math.lgamma(M - k + 1) + k * math.log(q) + (M - k) * math.log1p(-q)
    def tails(M, q, lo, hi):  # T[th] = Pr[Bin(M, q) >= th] for th in [lo, hi], summing far beyond hi
        top = min(M, hi + int(40 * math.sqrt(M)) + 50)
        acc = 0.0; out = {}
        for k in range(top, lo - 1, -1):
            acc += math.exp(logpmf(M, k, q))
            if k <= hi: out[k] = acc
        return out
    p = 0.55; Dl = 0.1
    for n in (100, 1000, 10000, 100000, 1000000):
        N = n * (n - 1) / 2; kap = math.ceil(2 * math.log(n) / math.log(1 / 0.6)) + 2; a = kap / n
        pp = (p - a * a) / (1 - a * a); M = n - 1; sg = math.sqrt(M * p * (1 - p))
        lo = max(0, int(M * p - 2 * sg)); hi = min(M, int(M * p + 9 * sg))
        T0 = tails(M, pp, lo, hi); T1 = tails(M, pp + (1 - pp) * a, lo, hi); Tr = tails(M, p, lo, hi)
        best = (-1, None)
        for th in range(lo + 1, hi + 1):
            D = N * ((1 - a) * T0[th] + a * T1[th] - Tr[th])
            I = M * math.exp(logpmf(M - 1, th - 1, p))  # exact dT/dq
            r = D / (1 + Dl * I)
            if r > best[0]: best = (r, (th, D, 1 + Dl * I))
        th, D, al = best[1]
        z = (th - M * p) / sg
        heur = kap ** 3 * (1 - p) ** 2 * z / (4 * Dl * sg)
        print('n=%d kappa=%d: worst th=%d N*defect=%.4g allowance=%.4g ratio=%.4g | z=%.3f, kappa^3(1-p)^2 z/(4 Delta sigma)=%.4g, times (1-1/allowance)=%.4g'
              % (n, kap, th, D, al, best[0], z, heur, heur * (1 - 1 / al)), flush=True)

if __name__ == '__main__':
    {'exact': exact, 'deg': deg}.get(sys.argv[1], lambda: None)()

# mode n6 (appended): F(a) - G(p) and Pr_random at n = 6, p' = 0.2, a = 0.5, for four functions of r1238 (Section 98).
def n6():
    n = 6; pairs = list(itertools.combinations(range(n), 2)); NP = 15
    pid = {e: i for i, e in enumerate(pairs)}
    EK = [0] * 64
    for K in range(64):
        for u, v in itertools.combinations([v for v in range(n) if K >> v & 1], 2): EK[K] |= 1 << pid[(u, v)]
    star = [sum(1 << pid[(min(u, v), max(u, v))] for u in range(n) if u != v) for v in range(n)]
    pc = [bin(x).count('1') for x in range(1 << NP)]
    tri = [EK[K] for K in range(64) if bin(K).count('1') == 3]; k4 = [EK[K] for K in range(64) if bin(K).count('1') == 4]
    fns = {'maxdeg>=4': lambda X: max(pc[X & s] for s in star) >= 4, 'maxdeg>=5': lambda X: max(pc[X & s] for s in star) >= 5,
           'triangle': lambda X: any(X & g == g for g in tri), 'K4': lambda X: any(X & g == g for g in k4)}
    a, pp = 0.5, 0.2; p = pp + (1 - pp) * a * a
    for name, f in fns.items():
        m = [1 if f(X) else 0 for X in range(1 << NP)]
        Fa = sum(a ** n * sum(pp ** pc[W] * (1 - pp) ** (NP - pc[W]) * m[W | EK[K]] for W in range(1 << NP)) for K in range(64))
        Gp = sum(p ** pc[X] * (1 - p) ** (NP - pc[X]) * m[X] for X in range(1 << NP))
        print('%-10s F-G=%+.6f Pr_random=%.4f' % (name, Fa - Gp, Gp), flush=True)

if __name__ == '__main__' and sys.argv[1] == 'n6': n6()

# mode star (appended, Section 102, Lemma STAR (c)): single-star functions g = AND(B fixed star pairs) AND [at least th of the
# other M - B star pairs], phi(q) = q^B Pr[Bin(M - B, q) >= th]. Reports
#   R1 = N |defect| / (kappa^3 phi'(p) / (4 p (1 - p)))            (the literal 'i.e.' clause of (c): claims R1 <= 1 + o(1))
#   R2 = N |defect| / (kappa^3 (1 + Delta phi'(p)) / (4 p (1 - p) Delta))   (the same against the full allowance 1 + Delta I)
#   R3 = N |defect| / (kappa^3 (1 - p')^2 sup_[p', q1] phi' / (4 q (1 - q)))   (the proved first clause of (c): must be <= 1)
def star():
    def logpmf(M, k, q):
        if k < 0 or k > M: return -1e300
        return math.lgamma(M + 1) - math.lgamma(k + 1) - math.lgamma(M - k + 1) + k * math.log(q) + (M - k) * math.log1p(-q)
    def tail_all(M, q):
        t = [0.0] * (M + 2)
        for k in range(M, -1, -1): t[k] = t[k + 1] + math.exp(logpmf(M, k, q))
        return t
    p = 0.55; Dl = 0.1
    for n in (200, 1000):
        N = n * (n - 1) / 2; kap = math.ceil(2 * math.log(n) / math.log(1 / 0.6)) + 2; a = kap / n
        pp = (p - a * a) / (1 - a * a); q1 = pp + (1 - pp) * a; M = n - 1
        qs = [pp + (q1 - pp) * i / 8 for i in range(9)]
        w1 = (0, None); w2 = (0, None); w3 = (0, None)
        for B in sorted(set([0, 1, 2, 3, 5, 8, 12, 20, 40, 80, M // 4, M // 2, M - 20, M - 1, M])):
            R = M - B
            T = {q: tail_all(R, q) for q in set(qs + [p])}
            def phi(q, th): return q ** B * T[q][th]
            def dphi(q, th):
                d = (B * q ** (B - 1) * T[q][th]) if B else 0.0
                if R and th >= 1: d += q ** B * R * math.exp(logpmf(R - 1, th - 1, q))
                return d
            for th in range(0, R + 1):
                if B == 0 and th == 0: continue
                D = N * abs((1 - a) * phi(pp, th) + a * phi(q1, th) - phi(p, th))
                if D < 1e-290 or D < N * 1e-11 * phi(p, th): continue  # second test: float cancellation (phi near 1), skipped
                dp = dphi(p, th)
                r1 = D / (kap ** 3 * dp / (4 * p * (1 - p))) if dp > 0 else float('inf')
                r2 = D / (kap ** 3 * (1 + Dl * dp) / (4 * p * (1 - p) * Dl))
                sup = max(dphi(q, th) / (4 * q * (1 - q)) for q in qs); r3 = D / (kap ** 3 * (1 - pp) ** 2 * sup) if sup > 0 else 0.0
                if r1 > w1[0]: w1 = (r1, (B, th, D, dp))
                if r2 > w2[0]: w2 = (r2, (B, th, D, dp))
                if r3 > w3[0]: w3 = (r3, (B, th, D, dp))
        for nm, w in (('R1', w1), ('R2', w2), ('R3', w3)):
            print('n=%d kappa=%d max %s = %.4g at B=%d th=%d (N|defect|=%.4g, phi\'(p)=%.4g)' % ((n, kap, nm, w[0]) + w[1]), flush=True)

if __name__ == '__main__' and sys.argv[1] == 'star': star()
