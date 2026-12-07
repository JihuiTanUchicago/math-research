#!/usr/bin/env python3
"""Auditor script (run 81): MILESTONE_B_FILTERS Sections 115 to 121 (rounds 1255 to 1261).
Standard library only.  Modes: dnfh, cnfh, adh, f181, anc, ulr, ancs (default: all).  Mode ancs: Section 122 (round 1262).
Independent of experiments/s41/r1255..r1258."""
import sys, math, random, itertools
from math import comb, log, exp, sqrt, pi
from fractions import Fraction as Fr

def pairs_of(n): return [(u, v) for u in range(n) for v in range(u + 1, n)]
def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        for c in itertools.combinations(xs, r): yield frozenset(c)
def EU(U): return {(u, v) for u in U for v in U if u < v}
def minimal(sets):
    sets = set(sets)
    return [s for s in sets if not any(t < s for t in sets)]

# ---------------------------------------------------------------- Section 115
def dnfh():
    print("== DNFH (Section 115) ==")
    # (1) B'_v exact (sup over m) against the quoted numbers and the Stirling bound
    for pp, quoted in [(0.5, {3: 10.6066, 5: 96.6875, 10: 32013.7, 20: 4.89446e9, 40: 1.60662e20}),
                       (0.25, {3: 2.5, 5: 7.875, 10: 180.426, 20: 131461.0, 40: 9.77772e10})]:
        Cp = 2 * pp ** -0.5 / log(1 / pp)
        for v, q in quoted.items():
            B = max(comb(m, v) * pp ** ((m - v) / 2) for m in range(v, 40 * v + 50))
            st = max(1.0, Cp ** v / sqrt(2 * pi * v))
            ok = abs(B - q) <= 1e-5 * q and B <= st and st <= Cp ** v
            print(f"p'={pp} v={v}: B'_v={B:.6g} quoted={q:.6g} Stirling={st:.6g} C_p={Cp:.4f} {'OK' if ok else 'MISMATCH'}")
    # (2) exact check of Pr[F_T(W) spans exactly V'] <= p'^|T - E(V')| <= p'^((m-v)/2) on random terms, 6 vertices
    rng = random.Random(1); P = pairs_of(6); worst = Fr(0); cnt = 0
    for trial in range(200):
        T = rng.sample(P, rng.randint(1, 7)); supp = set(x for e in T for x in e); m = len(supp)
        pp = Fr(rng.choice([1, 1, 2, 3]), rng.choice([4, 2, 5, 4]))
        if not 0 < pp < 1: continue
        prob = {}
        for mask in range(1 << len(T)):           # mask = pairs of T present in W
            F = [T[i] for i in range(len(T)) if not mask >> i & 1]
            Vp = frozenset(x for e in F for x in e)
            k = bin(mask).count("1")
            prob[Vp] = prob.get(Vp, 0) + pp ** k * (1 - pp) ** (len(T) - k)
        for Vp, pr in prob.items():
            out = sum(1 for e in T if not (e[0] in Vp and e[1] in Vp))
            assert pr <= pp ** out, (T, Vp)
            assert 2 * out >= m - len(Vp)
            cnt += 1; worst = max(worst, pr / pp ** out)
    print(f"exact check on {cnt} (term, V') pairs: Pr <= p'^|T - E(V')| and |T - E(V')| >= (m - v)/2 hold; max ratio {float(worst):.4f}")

# ---------------------------------------------------------------- Section 116
def cnfh():
    print("== CNFH (Section 116) ==")
    rng = random.Random(2); n = 6; P = pairs_of(n); V = range(n); bad = 0; tests = 0; maxratio = 0
    for trial in range(300):
        w = rng.randint(1, 4); nc = rng.randint(1, 6)
        clauses = [frozenset(rng.sample(P, rng.randint(1, w))) for _ in range(nc)]   # failing clauses (all fail in W)
        reps = [U for U in subsets(V) if all(EU(U) & S for S in clauses)]
        mins = minimal(reps)
        for v in range(0, n + 1):
            c = sum(1 for U in mins if len(U) <= v); tests += 1
            if c > 2 * w ** v: bad += 1
            if c > w ** v: maxratio = max(maxratio, c / w ** v)
        # branching tree: every minimal repair is a leaf
        leaves = set()
        def rec(U):
            for S in clauses:
                if not (EU(U) & S):
                    for e in S: rec(U | set(e))
                    return
            leaves.add(frozenset(U))
        rec(frozenset())
        assert set(mins) <= leaves
    print(f"{tests} (CNF, v) tests on 6 vertices: violations of #minimal repairs(|U| <= v) <= 2 w^v: {bad}; "
          f"largest count / w^v above 1: {maxratio}; every minimal repair is a leaf of the branching tree")
    # quoted v_0 for eps = 1/2, kappa = 3 t(n, p')  (t from Section 111: 35 at n = 1e6, p = 0.5)
    nn, kappa, wst = 1e6, 3 * 35, 1e3
    x = wst * kappa / nn
    v0 = next(v for v in range(2, 200) if 2 * nn ** 2 * x ** v / (1 - x) <= 1)
    print(f"least v_0 (p' = 0.5, n = 1e6, eps = 1/2, kappa = 105): {v0} (quoted 13)")

# ---------------------------------------------------------------- Section 117
def adh():
    print("== ADH (Section 117) ==")
    rng = random.Random(3); n = 6; P = pairs_of(n); V = range(n); worst = 0; tests = 0
    for trial in range(200):
        Ls = rng.randint(1, 3); s = rng.randint(2, 4)
        # missing sets F_T(W) of the terms of each failing DNF (nonempty, support <= s)
        dnfs = []
        for _ in range(rng.randint(1, 4)):
            terms = []
            for _ in range(rng.randint(1, Ls)):
                S = rng.sample(V, rng.randint(2, s)); E = sorted(EU(S))
                F = frozenset(rng.sample(E, rng.randint(1, len(E))))
                terms.append(frozenset(x for e in F for x in e))
            dnfs.append(terms)
        reps = [U for U in subsets(V) if all(any(t <= U for t in D) for D in dnfs)]
        mins = minimal(reps)
        for a in (Fr(1, 20), Fr(1, 8)):
            if Ls * a >= 1: continue
            for v0 in range(2, n + 1):
                lhs = sum(a ** len(U) for U in mins if len(U) >= v0)
                r0 = -(-v0 // s); x = Ls * a
                rhs = x ** r0 / (1 - x)            # sum_{r >= v0/s} (L_* a)^r, WITHOUT the factor 2
                tests += 1; worst = max(worst, float(lhs / rhs)); assert lhs <= rhs
    print(f"{tests} tests: sum over minimal repairs with |U| >= v_0 of a^|U| <= sum_(r >= v_0/s) (L_* a)^r (factor 2 not needed); max ratio {worst:.4f}")

# ---------------------------------------------------------------- Section 118
def f181():
    print("== F181 (Section 118): minimal repairs of D = OR_w AND_(u in U0) x_uw ==")
    # brute force: n = 7, U0 = {0,1,2}; minimal repairs are {w} + (non-neighbours of w in U0), NOT U0 + {w}
    rng = random.Random(4); n = 7; U0 = [0, 1, 2]; others = [3, 4, 5, 6]; differ = 0; fails = 0
    for trial in range(300):
        W = {(u, w) for u in U0 for w in others if rng.random() < 0.5}
        if any(all((u, w) in W for u in U0) for w in others): continue        # D(W) = 1
        fails += 1
        miss = {w: frozenset([w] + [u for u in U0 if (u, w) not in W]) for w in others}
        reps = [U for U in subsets(range(n)) if any(miss[w] <= U for w in others)]
        # check the repair notion against the function itself: D(W + E(U)) = 1
        for U in subsets(range(n)):
            val = any(all((u, w) in W or (u in U and w in U) for u in U0) for w in others)
            assert val == (U in set(reps))
        mins = set(minimal(reps))
        assert mins == set(minimal(miss.values()))
        if mins != {frozenset(U0 + [w]) for w in others}: differ += 1
    print(f"{fails} failing W: minimal repairs = minimal sets among {{w}} + nonneighbours(w); they differ from "
          f"{{U0 + w}} in {differ} cases")
    # expected total weight of the sets {w} + nonneighbours(w) on {D fails} (upper bound for the minimal-repair sum),
    # and the size-2 part (lower bound: a 2-set {u, w} is always minimal)
    print("  p'    n     m   quoted n a^(m+1)   E[sum_w a^(1+X_w); D fails]   size-2 part   N * size-2 part")
    for pp in (0.5, 0.25):
        for e in (6, 9, 12):
            nn = 10.0 ** e; kappa = 3 * log(nn); a = kappa / nn
            m = math.ceil(1.5 * log(nn) / log(1 / pp) - 1e-9)
            lq = log(nn) + (m + 1) * log(a)
            fail_others = exp((nn - m - 1) * math.log1p(-pp ** m))
            tot = (nn - m) * a * ((pp + (1 - pp) * a) ** m - pp ** m) * fail_others
            two = (nn - m) * a * a * m * (1 - pp) * pp ** (m - 1) * fail_others
            print(f"  {pp:<5} 1e{e:<3} {m:<3} {exp(lq) if lq > -700 else 0.0:.3g} (log10 = {lq / log(10):.1f})"
                  f"      {tot:.4g}      {two:.4g}      {two * nn * nn / 2:.4g}")

# ---------------------------------------------------------------- Section 119
def anc():
    print("== ANC (Section 119) ==")
    rng = random.Random(5); worst = 0; tests = 0
    for trial in range(150):
        u = rng.randint(1, 3); c = rng.randint(1, 3); pp = Fr(rng.randint(1, 4), 5)
        # anchored terms: for each w a list of nonempty subsets of E(w, U) (the parts t - E(U))
        terms = {w: [frozenset(rng.sample(range(u), rng.randint(1, u))) for _ in range(rng.randint(1, 3))] for w in range(c)}
        sigma = max(len(t) for ts in terms.values() for t in ts)
        # free terms on 2 extra independent pairs (non-anchored part of D^U): they only shrink the failure event
        extra = rng.choice([[], [frozenset([0])], [frozenset([0, 1])]])
        nb = c * u + 2; lhs = Fr(0)
        for mask in range(1 << nb):
            bit = lambda i: mask >> i & 1
            if any(all(bit(w * u + x) for x in t) for w in terms for t in terms[w]): continue
            if any(all(bit(c * u + x) for x in t) for t in extra): continue
            k = bin(mask).count("1")
            lhs += c * pp ** k * (1 - pp) ** (nb - k)       # on failure every w with an anchored term is cheap
        rhs = c * (1 - pp ** sigma) ** c
        assert lhs <= rhs and rhs <= min(c, 1 / (math.e * float(pp) ** sigma)) + 1e-12
        tests += 1; worst = max(worst, float(lhs / rhs))
    print(f"{tests} exact tests: E[1[D^U fails] #cheap] <= c (1 - p'^sigma)^c <= min(c, 1/(e p'^sigma)); max ratio {worst:.4f}")

# ---------------------------------------------------------------- Sections 120, 121
def mobius(f, K):
    """Df(U) for U subset of K, f a dict on frozensets"""
    D = {}
    for U in subsets(K):
        D[U] = sum((-1) ** (len(U) - len(X)) * f[X] for X in subsets(U))
    return D

def trunc_formula(f, K, v):
    """sum_{U subset K, |U| >= v} Df(U) = f(K) + sum_{j < v} (-1)^(v-j) C(k-j-1, v-j-1) sum_{|X| = j} f(X)   (k >= v >= 1)"""
    k = len(K)
    if k < v: return 0
    return f[frozenset(K)] + sum((-1) ** (v - len(X)) * comb(k - len(X) - 1, v - len(X) - 1) * f[X]
                                 for X in subsets(K) if len(X) < v)

def ulr():
    print("== ULR (Section 121) and SQR (Section 120) ==")
    # (a) all monotone f on 4 points (168 functions): Df(U) = signed count of families of minimal elements with union U;
    #     truncated-sum identity; bounds: author's 2^|K| and 'number of unions', auditor's 2^v C(k, v)
    K = range(4); allsub = list(subsets(K)); nmono = 0; viol_cnt = 0; viol_2k = 0; viol_aud = 0; ex = None
    for bitsf in range(1 << 16):
        f = {X: bitsf >> i & 1 for i, X in enumerate(allsub)}
        if any(f[X] > f[Y] for X in allsub for Y in allsub if X <= Y): continue
        nmono += 1
        if f[frozenset()]: continue
        D = mobius(f, K); mins = minimal([X for X in allsub if f[X]])
        fam = {}
        for J in subsets(range(len(mins))):
            if J:
                U = frozenset().union(*[mins[j] for j in J]); fam[U] = fam.get(U, 0) + (-1) ** (len(J) + 1)
        assert all(D[U] == fam.get(U, 0) for U in allsub)                       # ULR (a)
        for v in range(1, 5):
            T = sum(D[U] for U in allsub if len(U) >= v)
            assert T == trunc_formula(f, K, v)
            unions = sum(1 for U in fam if len(U) >= v)
            if abs(T) > unions:
                viol_cnt += 1
                if ex is None: ex = (sorted(map(sorted, mins)), v, T, unions)
            if abs(T) > 2 ** 4: viol_2k += 1
            if abs(T) > 2 ** v * comb(4, v): viol_aud += 1
            if unions == 0: assert T == 0
    print(f"monotone functions on 4 points: {nmono}; ULR (a) and the truncation identity hold for all")
    print(f"  |sum_(|U| >= v) Df(U)| > #unions of size >= v (middle term of ULR (b), pointwise): {viol_cnt} cases, e.g. "
          f"minimal repairs {ex[0]}, v_0 = {ex[1]}: sum = {ex[2]}, #unions = {ex[3]}")
    print(f"  violations of 2^|K| on 4 points: {viol_2k}; of the auditor bound 2^v C(k, v): {viol_aud}")
    # (b) random monotone f on 7 points: auditor bound
    rng = random.Random(6); K = range(7); allsub = list(subsets(K)); worst = 0
    for trial in range(60):
        gens = [frozenset(rng.sample(K, rng.randint(2, 4))) for _ in range(rng.randint(1, 8))]
        f = {X: int(any(g <= X for g in gens)) for X in allsub}
        for v in range(1, 8):
            T = trunc_formula(f, K, v)
            if trial < 10: assert T == sum(x for U, x in mobius(f, K).items() if len(U) >= v)
            assert abs(T) <= 2 ** v * comb(7, v); worst = max(worst, abs(T) / (2 ** v * comb(7, v)))
    print(f"  random monotone f on 7 points: |T| <= 2^v C(k, v) holds, max ratio {worst:.4f}")
    # (c) f = 1[|U| >= 2] (g = 'the graph has an edge', W empty): T = (-1)^v (k C(k-2, v-2) - C(k-1, v-1))
    first = None
    for k in range(2, 60):
        best = max(range(2, k + 1), key=lambda v: abs(k * comb(k - 2, v - 2) - comb(k - 1, v - 1)))
        val = abs(k * comb(k - 2, best - 2) - comb(k - 1, best - 1))
        if k <= 7:
            f = {X: int(len(X) >= 2) for X in subsets(range(k))}
            assert abs(trunc_formula(f, range(k), best)) == val
        if val > 2 ** k and first is None: first = (k, best, val)
    print(f"  f = 1[|U| >= 2]: least |K| with |T| > 2^|K|: k = {first[0]} at v_0 = {first[1]}: |T| = {first[2]} > 2^k = {2 ** first[0]}")
    # (d) exact counterexample to the middle inequality in expectation: g = 'at least one edge', n = 3, v_0 = 3
    a, pp = Fr(1, 10), Fr(1, 2)
    lhs = 2 * a ** 3 * (1 - pp) ** 3; mid = a ** 3 * (1 - pp) ** 3
    print(f"  n = 3, g = 'has an edge', v_0 = 3, a = {a}, p' = {pp}: |L_3| = {lhs} > middle term = {mid} (ratio 2)")
    # (e) the final inequality of ULR (b) as stated fails at degenerate parameters: n = 40, a = 1, v_0 = 20, p' = 1e-4
    n, v, pp = 40, 20, 1e-4
    T = n * comb(n - 2, v - 2) - comb(n - 1, v - 1)
    lhs = (1 - pp) ** comb(n, 2) * T; rhs = 2.0 ** n * sqrt((1 - pp) ** comb(n, 2))
    print(f"  n = 40, a = 1, v_0 = 20, p' = 1e-4, g = 'has an edge': |sum L_v| = {lhs:.4g} > (1+3a)^(n/2) Pr[B']^(1/2) = {rhs:.4g}: {lhs > rhs}")
    # (f) size of the repaired constant: 2^v0 sqrt(E C(|K|, v0)^2) against e^(3 kappa / 2), |K| ~ Poisson-like Bin(n, kappa/n)
    for nn, kappa in ((1e6, 105.0), (1e12, 219.0), (1e6, 41.45)):
        for v0 in (5, 10, 20):
            # E C(X, v)^2 = sum_u C(u, v) C(v, u - v) E C(X, u)  (u = |A cup B|), E C(X, u) <= kappa^u / u!
            m2 = sum(comb(u, v0) * comb(v0, u - v0) * exp(u * log(kappa) - math.lgamma(u + 1)) for u in range(v0, 2 * v0 + 1))
            print(f"  n = {nn:.0e}, kappa = {kappa}: v_0 = {v0}: ln(2^v0 sqrt(E C(|K|, v0)^2)) = {v0 * log(2) + 0.5 * log(m2):.1f}"
                  f"  against 3 kappa / 2 = {1.5 * kappa:.1f}")
    # check of the identity C(x, v)^2 = sum_u C(u, v) C(v, u - v) C(x, u)
    for x in range(0, 15):
        for v0 in range(0, 6):
            assert comb(x, v0) ** 2 == sum(comb(u, v0) * comb(v0, u - v0) * comb(x, u) for u in range(v0, 2 * v0 + 1))
    # SQR: number of minimal repairs inside K <= 2^|K| is trivial; nothing to compute.

# ---------------------------------------------------------------- Section 122
def ancs():
    print("== ANCs (Section 122) ==")
    rng = random.Random(7); n = 5; X = [0]; rest = [1, 2, 3, 4]; P = pairs_of(n); idx = {e: i for i, e in enumerate(P)}
    worst = 0; tests = 0
    for trial in range(120):
        s = rng.choice([1, 2, 2, 3]); pp = Fr(rng.randint(1, 4), 5); f = s * len(X) + comb(s, 2)
        cand = [frozenset(c) for c in itertools.combinations(rest, s)]
        A = rng.sample(cand, rng.randint(1, len(cand)))
        terms = []
        for S in A:
            free = [e for e in P if (e[0] in S or e[1] in S) and e[0] in set(S) | set(X) and e[1] in set(S) | set(X)]
            assert len(free) == f
            for _ in range(rng.randint(1, 2)):
                while True:
                    t = rng.sample(free, rng.randint(1, f))
                    if set(x for e in t for x in e) >= S: break        # the term meets every vertex of S
                terms.append(sum(1 << idx[e] for e in t))
        fail = Fr(0)
        for mask in range(1 << len(P)):
            if any(mask & t == t for t in terms): continue
            k = bin(mask).count("1"); fail += pp ** k * (1 - pp) ** (len(P) - k)
        Q = []
        for S in A:
            if all(not (S & T) for T in Q): Q.append(S)
        lhs = fail * len(A)
        assert len(A) <= len(Q) * s * n ** (s - 1) and fail <= (1 - pp ** f) ** len(Q)
        rhs = s * n ** (s - 1) / (math.e * float(pp) ** f)
        assert float(lhs) <= rhs; tests += 1; worst = max(worst, float(lhs) / rhs)
    print(f"{tests} exact tests on 5 vertices (|X| = 1, s <= 3): E[1[D^X fails] #A_s] <= s n^(s-1) / (e p'^f); max ratio {worst:.4f}")

MODES = {"dnfh": dnfh, "cnfh": cnfh, "adh": adh, "f181": f181, "anc": anc, "ulr": ulr, "ancs": ancs}
if __name__ == "__main__":
    for mname in (sys.argv[1:] or list(MODES)): MODES[mname]()
