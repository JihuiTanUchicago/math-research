# Second AI audit, run 92: MILESTONE_B_FILTERS_CLAUDE.md Sections 190 to 196 (rounds 1330 to 1336).
# Standard library only. Usage: python3 audit_r1330_r1336_newton_inc_star_vjunta.py [A B C D E F]
#   A  NEWTON' (R377) by brute force: non-symmetric m on 5 vertices, tail from the direct Moebius definition
#   B  INC (R375): gamma_l, linear form on random sequences, the examples of Section 192
#   C  STAR (R378): rho(2) = 1 in G(n, p); fails for a mixture over p
#   D  VJUNTA (R379): identity by brute force; the stated bound against the exact worst case
#   E  max-degree Poisson model (R376, Sections 193, 195, 196) recomputed with decimal (no mpmath)
#   F  K_s count profiles (R374, Section 191) in floats
import sys, math, random, itertools
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext
which = sys.argv[1:] or list("ABCDEF")
C = math.comb

def beta(k, v0):            # TAILF weights: Tail = f(K) + sum_{|V| < v0} beta_{|V|}/C(k,|V|) ... (here already times C(k, i))
    return [C(k, i) * (-1) ** (v0 - i) * C(k - i - 1, v0 - i - 1) for i in range(v0)]
def newton_err(a, k, v0):   # a(k) - P_{v0-1}[a](k), Lagrange form, exact on Fractions
    tot = a[k]
    for i in range(v0):
        w = Fr(1)
        for j in range(v0):
            if j != i: w *= Fr(k - j, i - j)
        tot -= a[i] * w
    return tot

if "A" in which:
    random.seed(1)
    n = 5; V = range(n); pairs = list(itertools.combinations(V, 2)); idx = {e: t for t, e in enumerate(pairs)}
    def E(S):
        b = 0
        for e in itertools.combinations(sorted(S), 2): b |= 1 << idx[e]
        return b
    m = [random.randint(0, 1) for _ in range(1 << len(pairs))]          # arbitrary, not symmetric, not monotone
    for (pn, pd) in [(1, 2), (1, 3)]:
        wt = [Fr(pn, pd) ** bin(W).count("1") * Fr(pd - pn, pd) ** (len(pairs) - bin(W).count("1")) for W in range(1 << len(pairs))]
        abar = []
        for i in range(n + 1):
            sets = list(itertools.combinations(V, i))
            abar.append(sum(wt[W] * m[W | E(S)] for W in range(1 << len(pairs)) for S in sets) / len(sets))
        for k in [3, 4, 5]:
            for v0 in range(1, k):
                tot = Fr(0); Ks = list(itertools.combinations(V, k))
                for K in Ks:
                    for u in range(v0, k + 1):
                        for U in itertools.combinations(K, u):
                            for j in range(u + 1):
                                for S in itertools.combinations(U, j):
                                    ES = E(S); sg = (-1) ** (u - j)
                                    tot += sg * sum(wt[W] * m[W | ES] for W in range(1 << len(pairs)))
                tot /= len(Ks)
                rhs = newton_err(abar, k, v0)
                alt = abar[k] + sum(b * abar[i] for i, b in enumerate(beta(k, v0)))
                assert tot == rhs == alt, (k, v0)
        print(f"A: NEWTON' exact for a random non-symmetric m, n = 5, p' = {pn}/{pd}, k = 3..5, all 1 <= v0 < k")

if "B" in which:
    def gam(k, v0):
        b = beta(k, v0); return [1 + sum(b[l:v0]) for l in range(1, v0)]
    for v0, k in [(5, 12), (5, 16), (5, 24), (5, 32), (7, 16)]:
        g = gam(k, v0); print(f"B: v0={v0} k={k} gamma_1..={g} max|gamma|={max(map(abs, g))}  gamma_1 = C(k-1,v0-1)(-1)^(v0-1): {g[0] == (-1)**(v0-1)*C(k-1, v0-1)}")
    random.seed(2)
    for _ in range(200):
        k = random.randint(6, 20); v0 = random.randint(1, 5)
        a = [Fr(random.randint(-9, 9)) for _ in range(k + 1)]; g = gam(k, v0)
        lin = sum((a[l] - a[l - 1]) * (g[l - 1] if l < v0 else 1) for l in range(1, k + 1))
        assert lin == newton_err(a, k, v0)
    print("B: increment form of INC exact on 200 random integer sequences")
    k, v0 = 16, 5
    def ferr(a): return a[k] - sum(a[i] * math.prod((k - j) / (i - j) for j in range(v0) if j != i) for i in range(v0))
    for name, a in [("C(i,2)", [C(i, 2) for i in range(k + 1)]), ("step at 6", [int(i >= 6) for i in range(k + 1)]),
                    ("step at 3", [int(i >= 3) for i in range(k + 1)]),
                    ("logistic scale 3 centre 8", [1 / (1 + math.exp(-(i - 8) / 3)) for i in range(k + 1)]),
                    ("Phi(C(i,2)/40)", [0.5 * (1 + math.erf(C(i, 2) / 40 / math.sqrt(2))) for i in range(k + 1)])]:
        print(f"B: {name}: delta={a[k]-a[0]:.4g} err={ferr(a):.4g}")

if "C" in which:
    n = 4; pairs = list(itertools.combinations(range(n), 2)); Np = len(pairs)
    random.seed(3)
    # random monotone m: upward closure of a few random edge sets (not symmetric)
    gens = [random.getrandbits(Np) | random.getrandbits(Np) for _ in range(3)]
    m = [int(any(W & g == g for g in gens)) for W in range(1 << Np)]
    def stats(p):
        wt = [p ** bin(W).count("1") * (1 - p) ** (Np - bin(W).count("1")) for W in range(1 << Np)]
        I = sum(wt[W] * (m[W | 1 << e] - m[W & ~(1 << e)]) for W in range(1 << Np) for e in range(Np))
        inc = sum(wt[W] * (m[W | 1 << e] - m[W]) for W in range(1 << Np) for e in range(Np)) / Np      # a(2) - a(1)
        return I, inc
    for p in [Fr(1, 2), Fr(1, 3), Fr(7, 10)]:
        I, inc = stats(p); print(f"C: G(4, {p}): rho(2) = {inc / ((1 - p) * I / Np)}")
    ps = [Fr(3, 10), Fr(7, 10)]; res = [stats(p) for p in ps]
    Ibar = sum(r[0] for r in res) / 2; incbar = sum(r[1] for r in res) / 2; pbar = sum(ps) / 2
    print(f"C: mixture p in {{3/10, 7/10}}: rho(2) with mean p and mean I = {float(incbar / ((1 - pbar) * Ibar / Np)):.4f} (not 1)")

if "D" in which:
    # identity: n = 6, S = {0,1,2}; m monotone in the 3 pairs inside S; W restricted to those pairs (m ignores the rest)
    n, S = 6, (0, 1, 2); sp = list(itertools.combinations(S, 2))
    random.seed(4)
    for trial in range(20):
        m = [0] * 8
        gens = [random.randint(1, 7) for _ in range(2)]
        for W in range(8): m[W] = int(any(W & g == g for g in gens))
        p = Fr(1, 3); wt = [p ** bin(W).count("1") * (1 - p) ** (3 - bin(W).count("1")) for W in range(8)]
        def ET(T): return sum(1 << t for t, e in enumerate(sp) if e[0] in T and e[1] in T)
        g = {T: sum(wt[W] * m[W | ET(T)] for W in range(8)) for r in range(4) for T in itertools.combinations(S, r)}
        def ff(x, j):
            r = Fr(1)
            for t in range(j): r *= (x - t)
            return r
        for i in range(n + 1):
            sets = list(itertools.combinations(range(n), i))
            lhs = sum(wt[W] * m[W | ET(set(Vs) & set(S))] for W in range(8) for Vs in sets) / len(sets)
            rhs = sum(g[T] * ff(i, len(T)) * ff(n - i, 3 - len(T)) / ff(n, 3) for T in g)
            assert lhs == rhs
    print("D: VJUNTA identity exact (n = 6, |S| = 3, 20 random monotone m)")
    # bound: worst case over 0 <= g_T <= 1 of |err| is at most sum_t C(s,t) |err(h_t)|
    worst = 0; worst2 = 0
    for n in [50, 200, 1000, 10**4, 10**6]:
        k = round(2 * math.log(n))
        for s in [3, 5, 8, 12, 20, 60]:
            if s > n // 4: continue
            for v0 in [3, 5, 7]:
                if v0 >= k: continue
                tot = Fr(0); pos = Fr(0); neg = Fr(0)
                for t in range(s + 1):
                    h = []
                    for i in range(k + 1):
                        x = Fr(1)
                        for j in range(t): x *= (i - j)
                        for j in range(s - t): x *= (n - i - j)
                        for j in range(s): x /= (n - j)
                        h.append(x)
                    e = newton_err(h, k, v0); tot += C(s, t) * abs(e)
                    if e > 0: pos += C(s, t) * e
                    else: neg -= C(s, t) * e
                # auditor Lemma VJUNTA': |err| <= sum_{u = v0}^{min(s,k)} C(k,u) 2^(u-1) C(s,u) / C(n,u) for every 0 <= g <= 1
                b2 = sum(Fr(C(k, u) * 2 ** (u - 1) * C(s, u), C(n, u)) for u in range(v0, min(s, k) + 1))
                if b2 > 0: worst2 = max(worst2, float(max(pos, neg) / b2))
                else: assert tot == 0
                B = sum(abs(b) for b in beta(k, v0))
                bound = (1 + B) * 2 ** s * Fr(2 * s * k, n) ** v0
                r = float(tot / bound); worst = max(worst, r)
                if n in (50, 1000) and s in (5, 12): print(f"D: n={n} k={k} s={s} v0={v0}: worst-case |err| / stated bound = {r:.3g}")
    print(f"D: largest ratio over the grid = {worst:.3g} (bound holds if <= 1)")
    print(f"D: auditor bound VJUNTA': largest (exact maximum of |err| over 0 <= g <= 1) / bound = {worst2:.3g} (holds if <= 1)")

if "E" in which:
    getcontext().prec = 90
    def tail_pmf(Nn, d):     # Pr[Bin(Nn, 1/2) >= d] as Decimal, and pmf at d - 1
        if d <= 0: return D(1)
        if d > Nn: return D(0)
        t = D(C(Nn, d)) / (D(2) ** Nn); tot = D(0); j = d
        while j <= Nn and (tot == 0 or t > tot * D(10) ** -80):
            tot += t; t = t * (Nn - j) / (j + 1); j += 1
        return tot
    def model(n, d, k):
        q0 = tail_pmf(n - 1, d)
        def om(L): return L - L * L / 2 + L * L * L / 6 if L < D(10) ** -25 else 1 - (-L).exp()      # 1 - exp(-L) without cancellation
        a = [om((n - i) * q0 + i * tail_pmf(n - i, d - (i - 1))) for i in range(k + 1)]
        # Russo: d/dp Pr[Bin(n-1,p) >= d] = (n-1) Pr[Bin(n-2,p) = d-1]
        I = (-(n * q0)).exp() * n * (n - 1) * D(C(n - 2, d - 1)) / (D(2) ** (n - 2))
        return a, I
    def nerr(a, k, v0):
        tot = a[k]
        for i in range(v0):
            w = D(1)
            for j in range(v0):
                if j != i: w = w * (k - j) / (i - j)
            tot -= a[i] * w
        return tot
    def median_d(n):
        lo, hi = n // 2, n - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if 1 - (-(n * tail_pmf(n - 1, mid))).exp() > D("0.5"): lo = mid
            else: hi = mid
        return hi
    for n in [10**3, 10**4, 10**5]:
        k = round(2 * math.log(n)); N = n * (n - 1) // 2; d = median_d(n); a, I = model(n, d, k)
        r = [float(abs(nerr(a, k, v0)) * N / (1 + I)) for v0 in (3, 5, 7)]
        rho = [float((a[i] - a[i - 1]) / ((i - 1) * D("0.5") * I / N)) for i in range(2, k + 1)]
        s_fit = (k - 2) / math.log(rho[-1])
        print(f"E: n={n} k={k} d={d} delta={float(a[k]-a[0]):.3g} I={float(I):.4g} N|err|/(1+I) v0=3,5,7: {r[0]:.3g}, {r[1]:.3g}, {r[2]:.3g}")
        print(f"E:   rho(2..4)={[round(x, 3) for x in rho[:3]]} rho(k-1), rho(k)={[round(x, 3) for x in rho[-2:]]} fitted s={s_fit:.1f} sqrt(n/ln n)={math.sqrt(n/math.log(n)):.1f}")
        print(f"E:   scale test of Section 193: sqrt(n/ln n) / (k N^(1/5)) = {math.sqrt(n/math.log(n)) / (k * N ** 0.2):.3g}")
    for n in [200, 1000]:
        k = round(2 * math.log(n)); N = n * (n - 1) // 2; dm = median_d(n)
        for frac in [0.0, 0.25, 0.5, 1.0]:
            d = int(round(dm + frac * (n - 2 - dm))); a, I = model(n, d, k)
            print(f"E: n={n} frac={frac} d={d} a(0)={a[0]:.3g} a(k)/a(0)={a[k]/a[0]:.3g} I={I:.3g} N|err|/(1+I) v0=5: {abs(nerr(a,k,5))*N/(1+I):.3g}  v0=7: {abs(nerr(a,k,7))*N/(1+I):.3g}")

if "F" in which:
    def Phi(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
    for s in [4, 5, 6]:
        prev = None
        for n in [10**3, 10**4, 10**5]:
            k = round(2 * math.log(n)); N = n * (n - 1) // 2; p = 0.5
            sig = math.sqrt(N * p * (1 - p)) * C(n - 2, s - 2) * p ** (C(s, 2) - 1)
            a = [Fr(Phi(sum(C(i, j) * C(n - i, s - j) * p ** (C(s, 2) - C(j, 2)) * (1 - p ** C(j, 2)) for j in range(2, min(i, s) + 1)) / sig)) for i in range(k + 1)]
            I = N * C(n - 2, s - 2) * p ** (C(s, 2) - 1) / sig / math.sqrt(2 * math.pi)
            r = float(abs(newton_err(a, k, 5))) * N / (1 + I)
            slope = "" if prev is None else f"  exponent in n since previous row: {math.log10(r / prev):.2f}"
            prev = r
            print(f"F: s={s} n={n} k={k} adv={float(a[k]-a[0]):.3g} I={I:.3g} N|err|/(1+I) v0=5: {r:.3g}{slope}")
