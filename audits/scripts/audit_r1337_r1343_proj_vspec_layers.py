# Audit run 93: Sections 197 to 204 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (rounds 1337 to 1343).
# Standard library only.  Usage: python3 audit_r1337_r1343_proj_vspec_layers.py [vspec|proj|tv|layers|window]
#  vspec : Lemma VSPEC and the Cauchy-Schwarz step of Corollary CS, exact (Fractions), n = 5, arbitrary real functions
#  proj  : Lemma PROJ (variance >= first projection >= p q mu'^2 / N), exact, n = 5
#  tv    : T_v = C(k,v) / sqrt(E #K_v); second differences of log T_v; table of Section 200
#  layers: table of Section 202 and the window width k - v_c against k - t (statement of Lemma LAYERS)
#  window: CLIQUE_s rows of the table of Section 203 (Poisson model) against the exact value a(k) = 1
import sys, math, itertools, random
from fractions import Fraction as F
from decimal import Decimal as D, getcontext

def setup(n):
    E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}
    return E, idx

def exp_under(f, Ne, p, fixed1=0):
    # E_W f(W | fixed1), W p-biased on Ne bits
    tot = F(0)
    for x in range(1 << Ne):
        c = bin(x).count('1'); tot += f[x | fixed1] * p**c * (1 - p)**(Ne - c)
    return tot

def vspec():
    n = 5; E, idx = setup(n); Ne = len(E); rng = random.Random(93)
    span = []
    for s in range(1 << Ne):
        vs = set()
        for b in range(Ne):
            if s >> b & 1: vs.update(E[b])
        span.append(len(vs))
    worst = 0; ncase = 0; cs_ok = True; cs_min_slack = None
    for trial in range(6):
        if trial < 3: f = [F(rng.randint(-3, 3)) for _ in range(1 << Ne)]        # arbitrary real-valued
        else: f = [F(rng.randint(0, 1)) for _ in range(1 << Ne)]                   # arbitrary Boolean, not monotone
        for p in [F(1, 2), F(1, 3), F(3, 5)]:
            q = 1 - p
            # g(S) = E[f prod_{e in S}(x_e - p)]  (so m-hat(S) r^|S| = g(S) / p^|S|, m-hat(S)^2 = g(S)^2 / (p q)^|S|)
            g = [f[x] * p**bin(x).count('1') * q**(Ne - bin(x).count('1')) for x in range(1 << Ne)]
            for b in range(Ne):
                bit = 1 << b
                for x in range(1 << Ne):
                    if not x & bit:
                        a0, a1 = g[x], g[x | bit]
                        g[x] = a0 + a1; g[x | bit] = q * a1 - p * a0
            c = [F(0)] * (n + 1); W = [F(0)] * (n + 1)
            for s in range(1 << Ne):
                sz = bin(s).count('1'); c[span[s]] += g[s] / p**sz; W[span[s]] += g[s]**2 / (p * q)**sz
            abar = []
            for i in range(n + 1):
                tot = F(0); cnt = 0
                for U in itertools.combinations(range(n), i):
                    mk = sum(1 << idx[e] for e in itertools.combinations(U, 2)); tot += exp_under(f, Ne, p, mk); cnt += 1
                abar.append(tot / cnt)
            for i in range(n + 1):   # a-bar(i) = sum_v c_v [i]_v / [n]_v
                assert abar[i] == sum(c[v] * F(math.perm(i, v), math.perm(n, v)) for v in range(n + 1))
            for v0 in range(1, n + 1):
                for k in range(v0, n + 1):
                    P = sum(abar[j] * math.prod(F(k - l, j - l) for l in range(v0) if l != j) for j in range(v0))
                    direct = abar[k] - P
                    formula = sum(c[v] * F(math.perm(k, v), math.perm(n, v)) for v in range(v0, k + 1))
                    worst = max(worst, abs(direct - formula)); ncase += 1
            for v in range(2, n + 1):   # c_v^2 <= C(n,v) W_v p^(-C(v,2))
                lhs = c[v]**2; rhs = math.comb(n, v) * W[v] / p**math.comb(v, 2)
                if lhs > rhs: cs_ok = False
            assert c[1] == 0 and W[1] == 0
    print(f"vspec: {ncase} cases (6 functions x 3 values of p x all v0 <= k <= 5), max |direct - formula| = {worst} (exact arithmetic)")
    print(f"vspec: Cauchy-Schwarz c_v^2 <= C(n,v) W_v p^(-C(v,2)) for all v: {cs_ok}")

def proj():
    n = 5; E, idx = setup(n); Ne = len(E); rng = random.Random(931); minratio = None
    for trial in range(8):
        f = [F(rng.randint(-5, 5)) for _ in range(1 << Ne)]
        if trial >= 4:   # monotone: count of triangles plus a random monotone threshold
            f = [F(sum(1 for a, b, c in itertools.combinations(range(n), 3) if x >> idx[(a, b)] & 1 and x >> idx[(a, c)] & 1 and x >> idx[(b, c)] & 1) + (bin(x).count('1') >= trial)) for x in range(1 << Ne)]
        for p in [F(1, 2), F(1, 4), F(2, 3)]:
            q = 1 - p
            def Ex(h, pp=p): return sum(h[x] * pp**bin(x).count('1') * (1 - pp)**(Ne - bin(x).count('1')) for x in range(1 << Ne))
            mu = Ex(f); var = Ex([v * v for v in f]) - mu * mu
            de = []
            for b in range(Ne):
                bit = 1 << b
                e1 = sum(f[x | bit] * p**bin(x & ~bit).count('1') * q**(Ne - 1 - bin(x & ~bit).count('1')) for x in range(1 << Ne) if not x & bit)
                e0 = sum(f[x] * p**bin(x).count('1') * q**(Ne - 1 - bin(x).count('1')) for x in range(1 << Ne) if not x & bit)
                de.append(e1 - e0)
            h = F(1, 10**6); num = (Ex(f, p + h) - Ex(f, p - h)) / (2 * h)
            assert abs(num - sum(de)) < F(1, 10**6), "Russo"
            first = p * q * sum(d * d for d in de); second = p * q * sum(de)**2 / Ne
            assert var >= first >= second
            if second > 0:
                r = float(var / second); minratio = r if minratio is None else min(minratio, r)
    print(f"proj: Var >= p q sum (d_e mu)^2 >= p q mu'^2 / N holds exactly in 24 cases (n = 5); Russo checked; min Var / last = {minratio:.3f}")

def logE(v, n, p): return sum(math.log(n - j) for j in range(v)) - math.lgamma(v + 1) + math.comb(v, 2) * math.log(p)   # no lgamma(n): cancellation for large n
def logT(v, k, n, p): return -math.comb(v, 2) / 2 * math.log(p) + sum(math.log(k - j) for j in range(v)) - 0.5 * (math.lgamma(v + 1) + sum(math.log(n - j) for j in range(v)))
def tclique(n, p):
    t = 3
    while logE(t, n, p) > -math.log(n): t += 1
    return t

def tv():
    bad = 0
    for n, p, k in [(10**4, 0.5, 23), (10**6, 0.5, 39), (10**9, 0.6, 81), (10**12, 0.5, 81)]:
        for v in range(2, k + 1):
            lhs = logT(v, k, n, p); rhs = math.log(math.comb(k, v)) - 0.5 * logE(v, n, p)
            if abs(lhs - rhs) > 1e-6 * max(1, abs(lhs)): bad += 1
    print(f"tv: identity T_v = C(k,v) / sqrt(E #K_v): mismatches = {bad}")
    print("tv: second differences of log T_v (negative = not convex), last layers:")
    for n, p, k in [(10**6, 0.5, 39), (10**6, 0.5, 29), (10**9, 0.6, 60)]:
        l = [logT(v, k, n, p) for v in range(0, k + 1)]
        neg = [v for v in range(4, k - 1) if l[v + 2] - 2 * l[v + 1] + l[v] < 0]
        print(f"   n={n:.0e} p={p} k={k}: second difference negative at v = {neg}")
    worst = (0, None)
    for p in [0.3, 0.5, 0.6, 0.8]:
        for n in [10**3, 10**4, 10**6, 10**9, 10**12]:
            for k in range(6, int(3 * math.log(n) / math.log(1 / p)) + 1):
                for v0 in [4, 5]:
                    l = [logT(v, k, n, p) for v in range(v0, k + 1)]
                    ex = max(l) - max(l[0], l[-1])
                    if ex > worst[0]: worst = (ex, (p, n, k, v0, v0 + l.index(max(l))))
    print(f"tv: max over a grid of log(max_v T_v / max(T_v0, T_k)) = {worst[0]:.4f} at (p, n, k, v0, argmax) = {worst[1]}")
    print("tv: table of Section 200 (v0 = 4):")
    for n, p, kf in [(10**6, .5, 1.0), (10**6, .5, 1.5), (10**6, .5, 2.0), (10**9, .5, 1.5), (10**9, .5, 2.0), (10**9, .6, 1.5), (10**9, .6, 2.0)]:
        L = math.log(n) / math.log(1 / p); k = int(kf * L); vals = [logT(v, k, n, p) for v in range(4, k + 1)]
        print(f"   n={n:.0e} p={p} k={k} ({kf}): max log10 T_v = {max(vals)/math.log(10):.1f} at v={4+vals.index(max(vals))}; log10 T_4 = {vals[0]/math.log(10):.1f}; t(n,p) = {tclique(n,p)}")

def vc_of(k, n, p, power=8):
    N = n * (n - 1) / 2; thr = math.log(math.log(n)**power / N); vmin = None; best = 1e99; vc = None
    for v in range(5, k + 1):
        lt = logT(v, k, n, p)
        if lt < best: best = lt; vmin = v
        if lt > thr and vc is None: vc = v - 1
    return (k if vc is None else vc), vmin

def layers():
    print("layers: table of Section 202")
    for p, n, kk in [(.5, 10**4, 0), (.5, 10**6, 0), (.5, 10**9, 0), (.5, 10**12, 0), (.5, 10**12, 1), (.6, 10**9, 0), (.6, 10**12, 1)]:
        t = tclique(n, p); k = t if kk == 0 else int(math.ceil(1.1 * t)); vc, vmin = vc_of(k, n, p)
        print(f"   p={p} n={n:.0e} t={t} k={k}: decreasing up to {vmin}, v_c={vc}, window {vc+1}..{k} ({k-vc} layers)")
    print("layers: window width k - v_c for k = (1 + eps) t;  t - v_c stays bounded, k - v_c is (k - t) + O(1), not O(log log n)")
    print("   p    n      t   eps   k    v_c  t-v_c  k-v_c  k-t  loglog(n)")
    for p in [0.5, 0.6]:
        for n in [10**6, 10**12, 10**24, 10**48, 10**96]:
            t = tclique(n, p)
            for eps in [0, 0.05, 0.1, 0.2, 0.5]:
                k = int(math.ceil((1 + eps) * t)); vc, _ = vc_of(k, n, p)
                print(f"   {p}  {n:.0e}  {t:4d}  {eps:4}  {k:4d}  {vc:4d}  {t-vc:4d}  {k-vc:5d}  {k-t:4d}  {math.log(math.log(n)):.2f}")

def window():
    getcontext().prec = 120
    def hyp(n, t, i, r): return F(math.comb(t, r) * math.comb(n - t, i - r), math.comb(n, i)) if 0 <= i - r <= n - t else F(0)
    def top(a, k, vc):
        d = list(a[:vc + 1]); coef = []
        for u in range(vc + 1):
            coef.append(d[0]); d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
        return a[k] - sum(math.comb(k, u) * coef[u] for u in range(vc + 1))
    p = F(1, 2)
    for n, t, vc in [(10**4, 23, 18), (10**6, 35, 30)]:
        k = t
        for s in [t, t - 1]:
            L = math.comb(n, s)
            Lam = [L * sum(hyp(n, s, i, r) * p**(math.comb(s, 2) - math.comb(r, 2)) for r in range(0, min(i, s) + 1)) for i in range(k + 1)]
            a = [1 - (-(D(x.numerator) / D(x.denominator))).exp() for x in Lam]
            # exact alternative: a_true(i) = Poisson-model value for i < s (first-moment regime), and exactly 1 for i >= s
            a_true = [a[i] if i < s else D(1) for i in range(k + 1)]
            print(f"window: n={n:.0e} k={k} v_c={vc} s={s}: Lambda(0)={float(Lam[0]):.3e} Lambda(k)={float(Lam[k]):.4f}; Poisson a(k)={float(a[k]):.4f}, "
                  f"window mass (Poisson model)={float(top(a,k,vc)):.4f}; with a(i) = 1 for i >= s: {float(top(a_true,k,vc)):.4f}")

what = sys.argv[1:] or ["vspec", "proj", "tv", "layers", "window"]
for w in what: globals()[w]()
