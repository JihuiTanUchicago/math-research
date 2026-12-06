#!/usr/bin/env python3
"""Audit run 66: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 7 to 12 (rounds 1148 to 1153).
Modes:
  tw    Lemma TW / DEL: the flip map is a labelled isomorphism K(B,c) -> K(B,c+e_u+e_v) (K3,3, Petersen, random cubic)
  band  Lemmas SAND, BB2, ASM (function level) and Theorem BAND with GENUINE Berkowitz circuits D_v obtained from two
        kinds of circuits with negations at the inputs (minterm DNF; Shannon decision tree with random variable order; mixed OR/AND-form
        Shannon trees with DNF or CNF leaves, which give two-sided slack)
  nots  NOT-gate count ceil(log2(n/b+1)) against log2 n - g for b = 2^(g-1), 2^g, 2^(g+1)
  mass  F154 (b): m * (max point mass of Binomial(n, p)), n = C(m,2)
Standard library only.  Usage: python3 audit_r1148_r1153_bands.py tw|band|nots|mass
"""
import sys, random, itertools, math

def karp(Badj, c):
    """vertices (v, assignment tuple over sorted incident edges) ; returns vertex list and edge set"""
    V = []
    inc = {v: sorted(tuple(sorted((v, u))) for u in Badj[v]) for v in Badj}
    for v in Badj:
        for a in itertools.product((0, 1), repeat=len(inc[v])):
            if sum(a) % 2 == c[v]:
                V.append((v, a))
    E = set()
    for (v, a), (u, b) in itertools.combinations(V, 2):
        if v == u: continue
        ok = True
        for i, e in enumerate(inc[v]):
            if e in inc[u] and a[i] != b[inc[u].index(e)]: ok = False
        if ok: E.add(frozenset(((v, a), (u, b))))
    return V, E, inc

def random_cubic(N, rng):
    while True:
        pts = [v for v in range(N) for _ in range(3)]; rng.shuffle(pts)
        adj = {v: set() for v in range(N)}; ok = True
        for i in range(0, 3 * N, 2):
            a, b = pts[i], pts[i + 1]
            if a == b or b in adj[a]: ok = False; break
            adj[a].add(b); adj[b].add(a)
        if not ok: continue
        seen = {0}; st = [0]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        if len(seen) == N: return adj

def mode_tw():
    rng = random.Random(1)
    K33 = {v: set(range(3, 6)) if v < 3 else set(range(3)) for v in range(6)}
    Pet = {v: set() for v in range(10)}
    for i in range(5):
        for a, b in ((i, (i + 1) % 5), (i, i + 5), (i + 5, (i + 2) % 5 + 5)):
            Pet[a].add(b); Pet[b].add(a)
    for name, B in (("K33", K33), ("Petersen", Pet), ("cubic12", random_cubic(12, rng)), ("cubic16", random_cubic(16, rng))):
        tested = 0
        for trial in range(6):
            c = {v: rng.randint(0, 1) for v in B}
            u = rng.choice(list(B)); v = rng.choice(sorted(B[u])); e = tuple(sorted((u, v)))
            c2 = dict(c); c2[u] ^= 1; c2[v] ^= 1
            V1, E1, inc = karp(B, c); V2, E2, _ = karp(B, c2)
            def phi(x):
                w, a = x
                if w in (u, v):
                    i = inc[w].index(e); a = a[:i] + (1 - a[i],) + a[i + 1:]
                return (w, a)
            assert sorted(map(phi, V1)) == sorted(V2)
            assert {frozenset(map(phi, ed)) for ed in E1} == E2
            # DEL: deleting class(u) from K(B,c) and from K(B,c+e_u) gives the same labelled graph
            c3 = dict(c); c3[u] ^= 1
            V3, E3, _ = karp(B, c3)
            assert {ed for ed in E1 if all(x[0] != u for x in ed)} == {ed for ed in E3 if all(x[0] != u for x in ed)}
            tested += 1
        print(name, "TW flip map is an isomorphism and DEL holds as labelled equality:", tested, "/ 6 trials")

# ---------- band part ----------
def random_monotone(n, rng):
    """random monotone function as truth table list over bitmasks: up-closure of random minterms on random levels"""
    N = 1 << n
    gens = [rng.getrandbits(n) for _ in range(rng.randint(1, 6))]
    lev = rng.randint(1, n - 1)
    gens = [g for g in gens] + [sum(1 << i for i in rng.sample(range(n), lev)) for _ in range(rng.randint(0, 5))]
    return [1 if any(g & x == g for g in gens if g) else 0 for x in range(N)]

def eval_minterm(f, n, x, negval):
    """minterm DNF of f with literal values: pos literal x_j, neg literal negval[j]"""
    for a in range(1 << n):
        if f[a]:
            ok = True
            for j in range(n):
                if (a >> j) & 1:
                    if not (x >> j) & 1: ok = False; break
                elif not negval[j]: ok = False; break
            if ok: return 1
    return 0

def eval_tree(f, n, order, x, negval, fixed=0, depth=0):
    """Shannon decision tree: (x_i AND f|x_i=1) OR (NOT x_i AND f|x_i=0), leaves constants"""
    if depth == n: return f[fixed]
    j = order[depth]
    r = 0
    if (x >> j) & 1: r = eval_tree(f, n, order, x, negval, fixed | (1 << j), depth + 1)
    if not r and negval[j]: r = eval_tree(f, n, order, x, negval, fixed, depth + 1)
    return r

def eval_mixed(f, n, order, forms, depth_max, x, negval, fixed=0, mask=0, depth=0, path=0):
    """Two-sided circuit with negations at the inputs: Shannon tree to depth depth_max, at each node either the
    OR form (x_i AND T1) OR (NOT x_i AND T0) or the AND form (x_i OR T0) AND (NOT x_i OR T1); at the leaves the
    minterm DNF or the maxterm CNF of the restricted function in the remaining variables (forms = random bits)."""
    if depth == depth_max:
        rest = [j for j in range(n) if not (mask >> j) & 1]
        use_cnf = forms[(path * 2 + 1) % len(forms)]
        if not use_cnf:
            for sub in range(1 << len(rest)):
                a = fixed | sum(1 << rest[i] for i in range(len(rest)) if (sub >> i) & 1)
                if f[a] and all(((x >> j) & 1) if (a >> j) & 1 else negval[j] for j in rest): return 1
            return 0
        for sub in range(1 << len(rest)):
            a = fixed | sum(1 << rest[i] for i in range(len(rest)) if (sub >> i) & 1)
            if not f[a] and not any(negval[j] if (a >> j) & 1 else ((x >> j) & 1) for j in rest): return 0
        return 1
    j = order[depth]; xj = (x >> j) & 1; nj = negval[j]
    T1 = lambda: eval_mixed(f, n, order, forms, depth_max, x, negval, fixed | (1 << j), mask | (1 << j), depth + 1, path * 2 + 1)
    T0 = lambda: eval_mixed(f, n, order, forms, depth_max, x, negval, fixed, mask | (1 << j), depth + 1, path * 2)
    if forms[(path * 2) % len(forms)]:
        return 1 if ((xj and T1()) or (nj and T0())) else 0
    return 1 if ((xj or T0()) and (nj or T1())) else 0

def mode_band():
    rng = random.Random(7)
    n = 7; N = 1 << n; wt = [bin(x).count("1") for x in range(N)]
    stats = dict(two_sided=0, funcs=0, sand=0, bands=0, band_fail=0, mono_fail=0, bb2=0, bb2_obstructed=0, asm=0)
    for trial in range(120):
        f = random_monotone(n, rng)
        kind = trial % 4; order = list(range(n)); rng.shuffle(order)
        forms = [rng.randint(0, 1) for _ in range(37)]; dmax = rng.randint(1, 4)
        def EV(x, nv):
            if kind == 0: return eval_minterm(f, n, x, nv)
            if kind == 1: return eval_tree(f, n, order, x, nv)
            return eval_mixed(f, n, order, forms, dmax, x, nv)
        D = []
        for v in range(n + 1):
            tab = []
            for x in range(N):
                negval = [1 if wt[x] - ((x >> j) & 1) >= v else 0 for j in range(n)]
                tab.append(EV(x, negval))
            D.append(tab)
        # true literals give f
        if True:
            for x in range(N):
                nv = [1 - ((x >> j) & 1) for j in range(n)]
                assert EV(x, nv) == f[x]
        stats["funcs"] += 1
        stats["two_sided"] += any(D[v][x] > f[x] for v in range(n + 1) for x in range(N)) and any(D[v][x] < f[x] for v in range(n + 1) for x in range(N))
        for v in range(n + 1):  # SAND
            for x in range(N):
                if wt[x] == v: assert D[v][x] == f[x]
                elif wt[x] < v: assert D[v][x] <= f[x]
                else: assert D[v][x] >= f[x]
            for x in range(N):  # monotone
                for j in range(n):
                    if not (x >> j) & 1: assert D[v][x] <= D[v][x | (1 << j)]
            stats["sand"] += 1
        # BAND, all 0 <= w <= t <= n
        G = {}
        for t in range(n + 1):
            G[(t, t)] = D[t]
            for w in range(t - 1, -1, -1):
                prev = G[(w + 1, t)]
                tab = []
                for x in range(N):
                    a = prev[x] if wt[x] >= w + 1 else 0
                    b = 0
                    if D[w][x]:
                        b = 1 if sum(prev[x | (1 << j)] for j in range(n)) >= n - w else 0
                    tab.append(a | b)
                G[(w, t)] = tab
                stats["bands"] += 1
                if any(tab[x] != f[x] for x in range(N) if w <= wt[x] <= t): stats["band_fail"] += 1
                if any(tab[x] > tab[x | (1 << j)] for x in range(N) for j in range(n) if not (x >> j) & 1): stats["mono_fail"] += 1
        # ASM at function level for b = 1, 2, 3: f = OR_j (G_j AND Th_{jb} AND NOT Th_{(j+1)b})
        for b in (1, 2, 3):
            for x in range(N):
                j = wt[x] // b
                assert G[(j * b, min(n, (j + 1) * b - 1))][x] == f[x]
            stats["asm"] += 1
        # BB2 with genuine D_w, D_{w+1} and all thresholds: phi exists iff no pair u (need 1), v (need 0) with gen(u) <= gen(v)
        for w in range(n):
            pts = [x for x in range(N) if wt[x] in (w, w + 1)]
            def gen(x): return (D[w][x], D[w + 1][x], wt[x])
            ones = {gen(x) for x in pts if f[x]}; zeros = {gen(x) for x in pts if not f[x]}
            exists = not any(all(p <= q for p, q in zip(a, c)) for a in ones for c in zeros)
            i_ = any(wt[x] == w and f[x] and not D[w + 1][x] for x in pts)
            ii = any(wt[x] == w + 1 and not f[x] and D[w][x] for x in pts)
            assert exists == (not (i_ and ii))
            stats["bb2"] += 1; stats["bb2_obstructed"] += (i_ and ii)
    print(stats)

def mode_nots():
    for n in (10**4, 10**6, 10**9):
        for g in (2, 4, 6):
            row = []
            for b in (2 ** (g - 1), 2 ** g, 2 ** (g + 1)):
                row.append((b, math.ceil(math.log2(n / b + 1)), round(math.log2(n) - g, 2)))
            print("n =", n, "g =", g, "(b, ceil(log2(n/b+1)), log2 n - g):", row)

def mode_mass():
    for m in (50, 100, 200, 400):
        n = m * (m - 1) // 2
        for p in (0.5, 0.9, 0.99):
            k = int((n + 1) * p)
            lg = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log(1 - p)
            print("m =", m, "p =", p, "m * max mass = %.3f" % (m * math.exp(lg)))

if __name__ == "__main__":
    {"tw": mode_tw, "band": mode_band, "nots": mode_nots, "mass": mode_mass}[sys.argv[1]]()
