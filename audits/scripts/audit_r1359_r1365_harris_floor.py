# Audit run 96: MILESTONE_B_FILTERS_CLAUDE.md Sections 220 to 226 (rounds 1359 to 1365; R401 to R407).
# Independent of the author's scripts (which need mpmath). Needs numpy; scipy only for T3/T4 binomial tails.
#   T1  Lemma HARRIS (R402): exhaustive exact check on 5 vertices (all 1024 graphs, all k-sets), random term families.
#   T1b Lemma HARRIS-S (R403): exhaustive exact check on 6 vertices, sunflowers with disjoint petals.
#   T2  table values of g, g/e, G_core (Sections 221, 222) and the claim 'a = 2 dominates g for x <= k/2'.
#   T3  edge-count advantages: exact binomial against the normal approximation used by the author (Sections 223 to 225).
#   T4  min-degree negative floor: independent-degree model (author's) against a Monte Carlo on true graphs, n = 200.
#   T5  Lemma MDW table (R407): Newton top window of the min-degree statistic, Decimal with 120 digits.
#   T6  Lemma FLOOR (R406): the matched min-degree floor up to n = 1e6 against the claimed order k^2 sqrt(ln n)/n^1.5.
import itertools, math, random, sys
from fractions import Fraction
from decimal import Decimal, getcontext
import numpy as np

def ff(k, a):
    r = 1
    for i in range(a): r *= (k - i)
    return r

# ---------- T1: HARRIS, exhaustive on nv vertices ----------
def setup(nv):
    pairs = list(itertools.combinations(range(nv), 2)); idx = {e: i for i, e in enumerate(pairs)}
    def emask(S): return sum(1 << idx[e] for e in itertools.combinations(sorted(S), 2))
    G = np.arange(1 << len(pairs), dtype=np.int64)
    pc = np.zeros(len(G), dtype=np.int64)
    for i in range(len(pairs)): pc += (G >> i) & 1
    return pairs, emask, G, pc

def adv_exact(nv, k, p, terms, S):
    pairs, emask, G, pc = S
    w = p ** pc * (1 - p) ** (len(pairs) - pc)
    tm = [emask(t) for t in terms]
    def A(H):
        r = np.zeros(len(H), dtype=bool)
        for m in tm: r |= (H & m) == m
        return r
    aN = A(G); PN = float((w * aN).sum())
    Ks = list(itertools.combinations(range(nv), k)); PY = 0.0
    for K in Ks: PY += float((w * A(G | emask(K))).sum())
    PY /= len(Ks)
    return PY - PN, 1 - PN

def g(x, k, n, p):
    return sum(math.comb(x, a) * p ** (-math.comb(a, 2)) * ff(k, a) / ff(n, a) for a in range(2, x + 1))

def T1():
    random.seed(1); nv = 5; S = setup(nv); worst = 0.0; cnt = 0
    for trial in range(240):
        k = random.choice([2, 3, 4]); p = random.choice([0.1, 0.3, 0.5, 0.8])
        terms = [tuple(random.sample(range(nv), random.choice([2, 3, 4]))) for _ in range(random.randint(1, 6))]
        adv, P0 = adv_exact(nv, k, p, terms, S)
        bound = P0 * sum(p ** math.comb(len(t), 2) * g(len(t), k, nv, p) for t in terms)
        assert adv <= bound + 1e-12, (k, p, terms, adv, bound)
        worst = max(worst, adv / bound); cnt += 1
    print("T1  HARRIS: %d random families on 5 vertices, bound holds; largest adv/bound = %.3f" % (cnt, worst))
    # pair-disjoint (independent) terms: adv <= mu exp(-mu) max g
    fams = [[(0, 1), (2, 3)], [(0, 1, 2), (2, 3, 4)], [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], [(0, 1, 2), (3, 4)]]
    worst = 0.0
    for terms in fams:
        for k in [2, 3, 4]:
            for p in [0.1, 0.3, 0.5, 0.8]:
                adv, P0 = adv_exact(nv, k, p, terms, S)
                mu = sum(p ** math.comb(len(t), 2) for t in terms); mg = max(g(len(t), k, nv, p) for t in terms)
                assert adv <= mu * math.exp(-mu) * mg + 1e-12 and adv <= mg / math.e + 1e-12
                worst = max(worst, adv / (mg / math.e))
    print("T1  independent form: 48 cases hold; largest adv/(max g / e) = %.3f" % worst)

def T1b():
    nv = 6; S = setup(nv); worst = 0.0; cnt = 0
    suns = [((0, 1), [(2,), (3,), (4,), (5,)]), ((0, 1, 2), [(3,), (4,), (5,)]), ((0, 1), [(2, 3), (4, 5)]),
            ((0, 1, 2), [(3,), (4, 5)]), ((0, 1, 2, 3), [(4,), (5,)])]
    for core, petals in suns:
        terms = [core + q for q in petals]; l = max(len(t) for t in terms); c = len(core)
        for k in [2, 3, 4]:
            for p in [0.1, 0.3, 0.5, 0.8]:
                adv, _ = adv_exact(nv, k, p, terms, S)
                mg = max(g(x, k, nv, p) for x in range(2, l + 1))
                Gc = p ** math.comb(c, 2) * g(c, k, nv, p)
                assert adv <= mg / math.e + Gc + 1e-12, (core, petals, k, p, adv, mg / math.e + Gc)
                worst = max(worst, adv / (mg / math.e + Gc)); cnt += 1
    print("T1b HARRIS-S: %d sunflower cases on 6 vertices hold; largest adv/bound = %.3f" % (cnt, worst))

# ---------- T2: tables of g ----------
def T2():
    print("T2  n k l | max g | g/e | index a of the largest term of g(l) | G_core(c = l/2)")
    for n, k, l in [(10**6, 8, 4), (10**6, 16, 8), (10**6, 32, 8), (10**6, 32, 16), (10**9, 8, 4), (10**9, 16, 8), (10**9, 32, 16)]:
        p = n ** (-2.0 / (k - 1)); mg = max(g(x, k, n, p) for x in range(2, l + 1))
        tl = [math.comb(l, a) * p ** (-math.comb(a, 2)) * ff(k, a) / ff(n, a) for a in range(2, l + 1)]
        c = l // 2; Gc = p ** math.comb(c, 2) * g(c, k, n, p)
        print("    %.0e %2d %2d | %.2e | %.2e | a = %d (share %.3f) | %.2e" % (n, k, l, mg, mg / math.e, 2 + tl.index(max(tl)), max(tl) / sum(tl), Gc))
    # the claim "a = 2 dominates for x <= k/2" at moderate n and large k, x = k/2
    for n, k in [(10**4, 32), (10**6, 64), (10**6, 100)]:
        p = n ** (-2.0 / (k - 1)); x = k // 2
        tl = [math.log(math.comb(x, a)) - math.comb(a, 2) * math.log(p) + math.log(ff(k, a)) - math.log(ff(n, a)) for a in range(2, x + 1)]
        print("    n = %.0e, k = %d, x = k/2: largest term of g at a = %d; ln(term_a / term_2) = %.1f" % (n, k, 2 + tl.index(max(tl)), max(tl) - tl[0]))

# ---------- T3: edge-count advantage ----------
def T3():
    from scipy.stats import binom, norm
    print("T3  n k delta | pos exact (threshold ceil(mean)) | pos normal approx (author) | a_0 formula phi(0) C(k,2)(1-p)/sd")
    for n in [200, 400, 800]:
        k = int(2 * math.log2(n)) + 2; p = 0.5; N = n * (n - 1) // 2; ds = math.comb(k, 2) * (1 - p) / N; ck = math.comb(k, 2)
        for delta in [1.0, 0.5, n ** -0.5, 0.0]:
            d = ds * (1 - delta); th = math.ceil(N * p)
            ex = binom.sf(th - 1 - ck, N - ck, p - d) - binom.sf(th - 1, N, p)
            mY = (N - ck) * (p - d) + ck; sY = math.sqrt((N - ck) * (p - d) * (1 - p + d))
            na = norm.cdf((mY - N * p) / sY) - 0.5
            print("    %d %d %.3f | %.3e | %.3e | %.3e" % (n, k, delta, ex, na, 0.3989 * ck * (1 - p) * delta / math.sqrt(N * p * (1 - p))))

# ---------- T4: min-degree floor ----------
def negfloor(n, k, p, d):
    from scipy.stats import binom
    best = (0, None)
    for th in range(int(0.3 * n), int(0.7 * n)):
        qx = binom.sf(th - 1, n - 1, p); q0 = binom.sf(th - 1, n - 1, p - d); qk = binom.sf(th - 1 - (k - 1), n - k, p - d)
        a = q0 ** (n - k) * qk ** k - qx ** n
        if a < best[0]: best = (a, th)
    return best

def T4(M=30000):
    print("T4  independent-degree model: n k delta | neg | theta")
    for n in [200, 400, 800]:
        k = int(2 * math.log2(n)) + 2; p = 0.5; N = n * (n - 1) // 2; ds = math.comb(k, 2) * (1 - p) / N
        for delta in [0.5, n ** -0.5, 0.0]:
            a, th = negfloor(n, k, p, ds * (1 - delta)); print("    %d %d %.3f | %.3e | %d" % (n, k, delta, -a, th))
    # Monte Carlo on true graphs, coupled uniforms, matched law d = d*, n = 200
    n = 200; k = int(2 * math.log2(n)) + 2; p = 0.5; N = n * (n - 1) // 2; d = math.comb(k, 2) * (1 - p) / N
    rng = np.random.default_rng(7); iu = np.triu_indices(n, 1); ths = list(range(80, 96)); cx = np.zeros(len(ths)); cy = np.zeros(len(ths)); diff2 = np.zeros(len(ths))
    for s in range(M):
        u = rng.random(N); X = np.zeros((n, n), dtype=np.int32); Y = np.zeros((n, n), dtype=np.int32)
        X[iu] = u < p; Y[iu] = u < p - d
        K = rng.choice(n, k, replace=False); Y[np.ix_(K, K)] = 1; Y = np.triu(Y, 1)
        mx = (X.sum(0) + X.sum(1)).min(); my = (Y.sum(0) + Y.sum(1)).min()
        for i, th in enumerate(ths):
            a = int(my >= th) - int(mx >= th); cx[i] += mx >= th; cy[i] += my >= th; diff2[i] += a * a
    advs = (cy - cx) / M; se = np.sqrt(diff2 / M - advs ** 2) / math.sqrt(M)
    i = int(np.argmin(advs))
    from scipy.stats import binom
    print("    Monte Carlo true graphs n = 200, k = %d, matched, M = %d: most negative adv = %.4f +- %.4f at theta = %d (P_X[min deg >= theta] = %.3f)" % (k, M, advs[i], se[i], ths[i], cx[i] / M))
    for th in (ths[i] - 1, ths[i], ths[i] + 1):
        j = ths.index(th); qx = binom.sf(th - 1, n - 1, p); q0 = binom.sf(th - 1, n - 1, p - d); qk = binom.sf(th - 1 - (k - 1), n - k, p - d)
        print("      theta = %d: Monte Carlo adv %.4f +- %.4f, P_X %.3f | independent model adv %.4f, P_X %.3f" % (th, advs[j], se[j], cx[j] / M, q0 ** (n - k) * qk ** k - qx ** n, qx ** n))

# ---------- T5: MDW ----------
def T5():
    getcontext().prec = 120
    def sf_table(Nb, pp):  # suffix sums S[th] = P[Bin(Nb, pp) >= th], th = 0..Nb+1
        q = 1 - pp; pm = [q ** Nb]
        for j in range(Nb): pm.append(pm[-1] * (Nb - j) / (j + 1) * pp / q)
        S = [Decimal(0)] * (Nb + 2)
        for j in range(Nb, -1, -1): S[j] = S[j + 1] + pm[j]
        return S
    def sf(S, th): return S[0] if th <= 0 else (Decimal(0) if th >= len(S) else S[th])
    print("T5  n k theta | adv = a(k) - null | a(k) - a(0) | layer >= 5 tail | N * top window v_c = k-6 | v_c = k-4 | share of a(k)-a(0) in layers 1..4")
    for n in [100, 200, 400, 800]:
        p = Decimal(1) / 2; N = n * (n - 1) // 2; k = 2
        while math.comb(n, k + 1) * 0.5 ** math.comb(k + 1, 2) >= 1: k += 1
        pp = p - Decimal(math.comb(k, 2)) / (2 * N)
        S0 = sf_table(n - 1, pp); Si = [None] + [sf_table(n - i, pp) for i in range(1, k + 1)]; Sx = sf_table(n - 1, p)
        best = None
        for th in range(int(0.35 * n), int(0.6 * n)):
            Q0 = sf(S0, th); a = [Q0 ** n] + [Q0 ** (n - i) * sf(Si[i], th - (i - 1)) ** i for i in range(1, k + 1)]
            adv = a[k] - sf(Sx, th) ** n
            if best is None or adv < best[0]: best = (adv, th, a)
        adv, th, a = best
        D = [a[:]]
        for v in range(1, k + 1): D.append([D[-1][j + 1] - D[-1][j] for j in range(len(D[-1]) - 1)])
        layer = [math.comb(k, v) * D[v][0] for v in range(k + 1)]
        assert abs(sum(layer) - a[k]) < Decimal(10) ** -100
        tail = lambda v0: sum(layer[v0:])
        print("    %d %d %d | %.3e | %.3e | %.3e | %.3e | %.3e | %.3f" % (n, k, th, adv, a[k] - a[0], tail(5), N * tail(k - 5), N * tail(k - 3), float(sum(layer[1:5]) / (a[k] - a[0]))))

# ---------- T6: asymptotic order of the matched min-degree floor (independent-degree model) ----------
def T6():
    from scipy.stats import binom
    print("T6  matched law, model: n k | most negative adv | / (k^2 sqrt(ln n)/n^1.5) [FLOOR] | / (k^3 ln n/n^2) [second order] | most positive adv")
    for n in [200, 800, 3200, 12800, 51200, 204800, 10**6]:
        k = int(2 * math.log2(n)) + 2; p = 0.5; N = n * (n - 1) // 2; d = math.comb(k, 2) * (1 - p) / N; sd = math.sqrt(n * p * (1 - p)); lo = 0.0; hi = 0.0
        for th in range(int(n * p - 9 * sd), int(n * p + 2 * sd)):
            a = math.exp((n - k) * binom.logsf(th - 1, n - 1, p - d) + k * binom.logsf(th - 1 - (k - 1), n - k, p - d)) - math.exp(n * binom.logsf(th - 1, n - 1, p))
            lo = min(lo, a); hi = max(hi, a)
        print("    %d %d | %.3e | %.3f | %.3f | %.1e" % (n, k, lo, -lo / (k * k * math.sqrt(math.log(n)) / n ** 1.5), -lo / (k ** 3 * math.log(n) / n ** 2), hi))

if __name__ == "__main__":
    T1(); T1b(); T2(); T3(); T4(int(sys.argv[1]) if len(sys.argv) > 1 else 30000); T5(); T6()
