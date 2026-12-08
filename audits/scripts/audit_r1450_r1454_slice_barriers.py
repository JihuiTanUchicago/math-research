#!/usr/bin/env python3
"""Second AI audit, run 110: MILESTONE_B_FILTERS_CLAUDE.md Sections 311 to 315 (R493 to R497).
Standard library only. About 20 s.
A. R493 (i) on the slice: the threshold T_m(x_{-e}) is increasing and has error 0 (counterexample to the slice
   sentence); the repaired bound  err >= min(p,1-p) - (1-p) s/m  for increasing f with minterms of size <= s
   (and the coupling inequality a0 - a1 <= s/m), exhaustive over a small slice, random monotone DNFs.
B. R495 (i), (ii): stretch = -log2 E_X[cl_k], numbers.  R496 (i), (ii): seed length, attack cost.
C. R496 (v) / R497 (i): the naive embedding (pad an n-slice graph to N vertices) is not the N-slice law
   (exact TV at small sizes); the repaired embedding (resample the inner edge count) is exact on the null side
   (exhaustive at small sizes); TV of the two inner-count laws (null / planted) at the sizes of route B.
"""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb, lgamma, log, exp

random.seed(20261208)
LOG2 = log(2.0)

def lcomb(a, b):
    return lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)

# ---------------------------------------------------------------- A
def part_A():
    print("A. R493 (i) on the slice")
    for (M, m) in [(10, 4), (15, 5), (15, 7)]:
        e = 0
        sl = [frozenset(c) for c in itertools.combinations(range(M), m)]
        p = Fr(m, M)
        # counterexample: T_m(x_{-e}) = [number of edges other than e >= m]
        err = Fr(sum(1 for G in sl if (len(G - {e}) >= m) != (e not in G)), len(sl))
        print(f"  M={M} m={m}: increasing f = T_m(x_(-e)): slice error = {err}  (claimed lower bound min(p,1-p) = {min(p,1-p)})")
        worst = None; viol = 0; viol_c = 0; trials = 0
        for s in (1, 2, 3):
            for _ in range(400):
                nt = random.randint(1, 8)
                terms = [frozenset(random.sample(range(M), random.randint(1, s))) for _ in range(nt)]
                f = lambda G: any(t <= G for t in terms)
                n1 = sum(1 for G in sl if e in G); n0 = len(sl) - n1
                a1 = Fr(sum(1 for G in sl if e in G and f(G)), n1)
                a0 = Fr(sum(1 for G in sl if e not in G and f(G)), n0)
                er = p * a1 + (1 - p) * (1 - a0)
                bound = min(p, 1 - p) - (1 - p) * Fr(s, m)
                trials += 1
                if a0 - a1 > Fr(s, m): viol_c += 1
                if er < bound: viol += 1
                slack = er - bound
                if worst is None or slack < worst[0]: worst = (slack, s, float(er), float(bound))
        print(f"    {trials} random monotone DNFs of width <= s (s = 1, 2, 3): violations of a0 - a1 <= s/m: {viol_c}; of err >= min(p,1-p) - (1-p)s/m: {viol}; least slack {float(worst[0]):.4f} (s={worst[1]}, err={worst[2]:.4f}, bound={worst[3]:.4f})")

# ---------------------------------------------------------------- B
def part_B():
    print("B. R495 (i),(ii) stretch; R496 (i),(ii) seed length and attack cost  (k = round(ln n), m = round(e^-2 M))")
    # identity, exact integers, small case
    for (n, k, m) in [(8, 3, 9), (10, 4, 20), (12, 4, 20)]:
        M = comb(n, 2); K2 = comb(k, 2)
        lhs = Fr(comb(M, m), comb(n, k) * comb(M - K2, m - K2))
        Ecl = Fr(comb(n, k)); 
        for i in range(K2): Ecl *= Fr(m - i, M - i)
        print(f"  n={n} k={k} m={m}: #outputs/#seeds = {lhs} ; 1/E_X[cl_k] = {1/Ecl} ; equal: {lhs == 1/Ecl}")
    for ex in (3, 6, 12, 24):
        n = 10 ** ex; k = round(log(n)); M = n * (n - 1) // 2; m = round(exp(-2) * M) if ex <= 6 else (M * 1353352832366127 // 10 ** 16)
        K2 = k * (k - 1) // 2
        lck = sum(log((n - i) / (i + 1)) for i in range(k))          # log C(n,k) without cancellation
        lE = lck + sum(log((m - i) / (M - i)) for i in range(K2))
        stretch = -lE / LOG2
        s = (lcomb(n, k) + lcomb(M - K2, m - K2)) / LOG2
        attack = k * log(n) / LOG2
        print(f"  n=1e{ex} k={k}: stretch {stretch:7.1f} bits = {stretch/(log(n)/LOG2):.2f} log2 n ; seed s = {s:.3e} = {s/M:.3f} M ; log2 n^k = {attack:.0f} = {attack/(log(s)/LOG2)**2:.2f} (log2 s)^2")

# ---------------------------------------------------------------- C
def hyp_window(Npop, Ksucc, draws, lo, hi):
    """Hypergeometric pmf on [lo, hi] by the ratio recurrence, normalised on the window (window = +-12 sd)."""
    mode = int((draws + 1) * (Ksucc + 1) / (Npop + 2))
    w = {mode: 1.0}
    for j in range(mode, hi):
        w[j + 1] = w[j] * (Ksucc - j) * (draws - j) / ((j + 1) * (Npop - Ksucc - draws + j + 1))
    for j in range(mode, lo, -1):
        w[j - 1] = w[j] * j * (Npop - Ksucc - draws + j) / ((Ksucc - j + 1) * (draws - j + 1))
    tot = sum(w.values())
    return {j: v / tot for j, v in w.items()}

def part_C():
    print("C. R496 (v) / R497 (i): embedding an n-slice instance into N vertices")
    # exact small cases: vertices 0..N-1, A = a uniformly random n-subset.
    for (N, n, mN) in [(5, 3, 4), (5, 4, 4), (6, 4, 5), (6, 4, 7)]:
        MN = comb(N, 2); Mn = comb(n, 2)
        mn = round(Fr(mN, MN) * Mn)
        pairs = list(itertools.combinations(range(N), 2))
        idx = {pr: i for i, pr in enumerate(pairs)}
        target = Fr(1, comb(MN, mN))
        naive = {}; rep = {}
        subsets = list(itertools.combinations(range(N), n))
        # law of the inner count under the N-slice
        law = {j: Fr(comb(Mn, j) * comb(MN - Mn, mN - j), comb(MN, mN)) for j in range(0, Mn + 1) if 0 <= mN - j <= MN - Mn}
        for A in subsets:
            inner = [idx[pr] for pr in itertools.combinations(A, 2)]
            outer = [i for i in range(MN) if i not in inner]
            wA = Fr(1, len(subsets))
            # naive: uniform m_n-subset inside, uniform (mN - mn)-subset outside
            for I in itertools.combinations(inner, mn):
                for O in itertools.combinations(outer, mN - mn):
                    G = frozenset(I) | frozenset(O)
                    naive[G] = naive.get(G, 0) + wA / (comb(Mn, mn) * comb(MN - Mn, mN - mn))
            # repaired: H uniform m_n-subset; j ~ law; add (uniform among non-edges) or delete (uniform among edges)
            # |j - m_n| pairs; outside uniform (mN - j)-subset.  Adding / deleting uniformly maps the uniform
            # m_n-slice to the uniform j-slice, so enumerate directly and verify that fact at the same time.
            for I in itertools.combinations(inner, mn):
                wI = wA / comb(Mn, mn)
                for j, pj in law.items():
                    if j >= mn:
                        non = [i for i in inner if i not in I]
                        mods = [frozenset(I) | frozenset(c) for c in itertools.combinations(non, j - mn)]
                    else:
                        mods = [frozenset(I) - frozenset(c) for c in itertools.combinations(I, mn - j)]
                    for I2 in mods:
                        for O in itertools.combinations(outer, mN - j):
                            G = I2 | frozenset(O)
                            rep[G] = rep.get(G, 0) + wI * pj / (len(mods) * comb(MN - Mn, mN - j))
        tv_naive = sum(abs(naive.get(frozenset(c), 0) - target) for c in itertools.combinations(range(MN), mN)) / 2
        tv_rep = sum(abs(rep.get(frozenset(c), 0) - target) for c in itertools.combinations(range(MN), mN)) / 2
        print(f"  N={N} n={n} m_N={mN} m_n={mn}: TV(naive embedding, N-slice) = {tv_naive} = {float(tv_naive):.4f} ; TV(repaired embedding, N-slice) = {tv_rep}")
    # inner-count laws at route-B sizes: null Hyp(M_N, m_N, M_n) against planted K2 + Hyp(M_N-K2, m_N-K2, M_n-K2)
    print("  TV between the inner edge-count laws (null / planted, K inside A), N = n^2, and P[a clique edge is deleted]:")
    for n in (10 ** 3, 10 ** 4, 10 ** 5):
        k = round(log(n)); K2 = comb(k, 2); N = n * n
        Mn = comb(n, 2); MN = comb(N, 2); mN = round(exp(-2) * MN); mn = round(exp(-2) * Mn)
        p = mN / MN
        mean = Mn * p; sd = math.sqrt(Mn * p * (1 - p) * (1 - Mn / MN))
        lo = int(mean - 12 * sd); hi = int(mean + 12 * sd) + K2
        tv = 0.0; edel = 0.0
        A_ = hyp_window(MN, mN, Mn, lo, hi)                          # null: inner count
        B_ = hyp_window(MN - K2, mN - K2, Mn - K2, lo - K2, hi - K2) # planted: inner count minus K2
        for j in range(lo, hi + 1):
            a = A_.get(j, 0.0); b = B_.get(j - K2, 0.0)
            tv += abs(a - b)
            if j < mn: edel += a * (mn - j) * K2 / mn             # union bound: deleted edges uniform among m_n edges
        print(f"   n={n} k={k}: sd of the inner count = {sd:.1f}, shift about K2(1-p) = {K2*(1-p):.1f}, TV = {tv/2:.2e}, P[clique edge deleted] <= {edel:.2e}; k^2/n = {k*k/n:.1e}")

part_A(); part_B(); part_C()
