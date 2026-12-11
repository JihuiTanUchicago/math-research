"""Second AI audit, run 163: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 233 to 336 (rounds 541 to 550: R095 to R098).
Standard library only.  python3 audit_slice_strength_fq_r541_550.py
T1  constant-sum labelling: counterexample to the wording of round 542; the paper's hypothesis excludes it;
    labelling of the round-542 gadget (injective, constant sum, antichain) by an independent implementation.
T2  gap lemma 9n + minUnsat/3 <= VC(G_phi) <= 9n + minUnsat on random bom formulas (exact VC, exact minUnsat).
T3  R096 and R097 exhaustively on 2x2x2x2 tensors over F_2 (exact partition rank of all 65536 tensors).
T4  degeneration lemma of R098 over F_2 itself (no algebraic closure): a trilinear form vanishing as a function on a
    subspace W vanishes on A x B x C for the graded limit A + B + C of W.
"""
import itertools, random
rng = random.Random(163)

# ---------------------------------------------------------------- T1
def label(edges, N, M):
    """paper Lemma 'constant-sum labelling', k = 3. returns labels or None if some vertex is unlabeled"""
    deg = [0] * N
    for e in edges:
        for v in e: deg[v] += 1
    K = 4 ** (N + 5); lab = {}; cnt = [0]
    def fresh():
        cnt[0] += 1; return 4 ** cnt[0]
    for e in M:
        lab[e[0]] = fresh(); lab[e[1]] = fresh(); lab[e[2]] = K - lab[e[0]] - lab[e[1]]
    for v in range(N):
        if deg[v] >= 2 and v not in lab: lab[v] = fresh()
    for e in edges:
        if e in M: continue
        priv = [v for v in e if deg[v] == 1]
        assert priv
        for p in priv[1:]: lab[p] = fresh()
        p = priv[0]; lab[p] = K - sum(lab[v] for v in e if v != p)
    return lab, K
def check_label(edges, N, part, lab, K):
    sums = all(sum(lab[v] for v in e) == K for e in edges)
    inj = all(len({lab[v] for v in range(N) if part[v] == p}) == sum(1 for v in range(N) if part[v] == p) for p in range(3))
    vec = [tuple(lab[v] for v in sorted(e, key=lambda v: part[v])) for e in edges]
    anti = not any(all(a <= b for a, b in zip(x, y)) or all(b <= a for a, b in zip(x, y)) for x, y in itertools.combinations(vec, 2))
    return sums, inj, anti
def t1():
    # counterexample to the round-542 wording: vertices p=0,t=1 (part 0), u=2,u'=3 (part 1), v=4,v'=5 (part 2)
    edges = [(0, 2, 4), (1, 2, 4), (1, 3, 5)]; part = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2, 5: 2}
    # e1 = {p,u,v} has private p; g = {t,u,v} is the matching M (no private vertex); e3 = {t,u',v'} has private u', v'.
    # "no two edges with private vertices share both other vertices" holds (e1, e3 share nothing).
    # any labelling with constant sums has lab[p] = lab[t]: not injective on part 0.
    lab, K = label(edges, 6, [(1, 2, 4)])
    print("T1a counterexample to the note's wording: (sums, injective, antichain) =", check_label(edges, 6, part, lab, K),
          " forced: lab[p] - lab[t] =", lab[0] - lab[1])
def bom_random(n):
    """random bom formula: n divisible by 3; each variable once in a 3-clause, twice in 2-clauses"""
    vs = list(range(1, n + 1)); rng.shuffle(vs)
    c3 = [[rng.choice((1, -1)) * v for v in vs[i:i + 3]] for i in range(0, n, 3)]
    while True:
        half = vs * 2; rng.shuffle(half)
        c2 = [[half[i], half[i + 1]] for i in range(0, 2 * n, 2)]
        if all(a != b for a, b in c2): break
    c2 = [[rng.choice((1, -1)) * a, rng.choice((1, -1)) * b] for a, b in c2]
    return c3, c2
def bom_cycles(psi, nv):
    """copy-cycle construction from an exact 3-CNF psi"""
    occ = {}; c3 = []; nxt = 0
    for C in psi:
        D = []
        for l in C:
            nxt += 1; occ.setdefault(abs(l), []).append(nxt); D.append(nxt if l > 0 else -nxt)
        c3.append(D)
    c2 = []
    for v, L in occ.items():
        for i in range(len(L)): c2.append([L[i], -L[(i + 1) % len(L)]])
    return c3, c2, nxt
def gadget(c3, c2, n):
    part = {}; edges = []; node = 0; slots = {}; used = {}; cyc = {}
    for k in range(1, n + 1):
        cyc[k] = list(range(node, node + 18)); node += 18
        for i in range(18): part[cyc[k][i]] = i % 3
        for i in range(18):
            a, b = cyc[k][i], cyc[k][(i + 1) % 18]; part[node] = 3 - part[a] - part[b]; edges.append((a, b, node)); node += 1
    def take(lit, p):
        key = (abs(lit), p, lit > 0); j = used.get(key, 0); used[key] = j + 1
        return [cyc[abs(lit)][i] for i in range(18) if i % 3 == p and (i % 2 == 0) == (lit > 0)][j]
    E3 = [tuple(take(l, p) for p, l in enumerate(C)) for C in c3]
    E2 = []
    for C in c2:
        part[node] = 2; E2.append((take(C[0], 0), take(C[1], 1), node)); node += 1
    return edges + E3 + E2, node, part, E3, E2, cyc
def min_unsat(c3, c2, n):
    best = 10 ** 9
    for a in range(1 << n):
        u = sum(1 for C in c3 + c2 if not any(((a >> (abs(l) - 1)) & 1) == (l > 0) for l in C))
        best = min(best, u)
    return best
CYC = {}
def cyc_cover(forced):
    """minimum vertex cover of the 18-cycle containing the positions in 'forced' (DP over the cycle, cached)"""
    key = tuple(sorted(forced))
    if key not in CYC:
        best = 99
        for first in (0, 1):
            if 0 in forced and not first: continue
            cur = {first: first}                       # state: is vertex i in the cover -> min size
            for i in range(1, 18):
                nxt = {}
                for prev, c in cur.items():
                    for x in (0, 1):
                        if i in forced and not x: continue
                        if not prev and not x: continue    # edge (i-1, i)
                        if c + x < nxt.get(x, 99): nxt[x] = c + x
                cur = nxt
            for last, c in cur.items():
                if (last or first) and c < best: best = c  # edge (17, 0)
        CYC[key] = best
    return CYC[key]
def exact_vc(c3, c2, n):
    """exact VC(G_phi): free nodes are never needed (swap); choose a covering literal node for each clause edge"""
    edges, N, part, E3, E2, cyc = gadget(c3, c2, n)
    pos = {}
    for k in cyc:
        for i, v in enumerate(cyc[k]): pos[v] = (k, i)
    cl = [e for e in E3] + [e[:2] for e in E2]
    best = 10 ** 9
    for choice in itertools.product(*[range(len(e)) for e in cl]):
        forced = {k: set() for k in cyc}
        for e, j in zip(cl, choice):
            k, i = pos[e[j]]; forced[k].add(i)
        tot = sum(cyc_cover(forced[k]) for k in cyc)
        best = min(best, tot)
    return best
def gen_random(n, k3):
    """generalized bounded formula: every variable in at most 3 clause slots; k3 3-clauses, the rest 2-clauses.
    The proof of the gap lemma uses only: at most 3 used literal nodes per gadget, each in one clause edge."""
    while True:
        slots = [v for v in range(1, n + 1) for _ in range(3)]; rng.shuffle(slots)
        c3 = [slots[3 * i:3 * i + 3] for i in range(k3)]; rest = slots[3 * k3:]
        c2 = [rest[i:i + 2] for i in range(0, len(rest) - 1, 2)]
        if all(len(set(C)) == len(C) for C in c3 + c2): break
    sg = lambda C: [rng.choice((1, -1)) * v for v in C]
    return [sg(C) for C in c3], [sg(C) for C in c2]
def t2b():
    assert cyc_cover(()) == 9 and cyc_cover((0, 1)) == 10 and cyc_cover((0, 2, 4)) == 9 and cyc_cover((0, 3)) == 10
    hist = {}; tight_low = tight_up = 0
    for trial in range(1500):
        n = rng.choice((4, 5, 6, 7, 8)); k3 = rng.choice((0, 0, 0, 1, 2))
        c3, c2 = gen_random(n, k3)
        edges, N, part, E3, E2, cyc = gadget(c3, c2, n)
        lab, K = label(edges, N, E3) if len({v for e in E3 for v in e}) == 3 * len(E3) else (None, None)
        if lab: assert all(check_label(edges, N, part, lab, K))
        mu = min_unsat(c3, c2, n); ex = exact_vc(c3, c2, n) - 9 * n
        assert ex == mu, (c3, c2, mu, ex)    # sharpened form (auditor note N3): VC = 9n + minUnsat
        hist[(mu, ex)] = hist.get((mu, ex), 0) + 1
    print("T2b generalized formulas (<= 3 occurrences, 2- and 3-clauses), 1500 instances, VC = 9n + minUnsat asserted; histogram (minUnsat, VC - 9n):", sorted(hist.items()))
def t2c():
    """adversarial signs: for each structure keep the sign pattern with the largest minUnsat among 300"""
    hist = {}
    for trial in range(40):
        n = rng.choice((6, 7, 8)); k3 = rng.choice((0, 0, 1, 2))
        best = None
        base3, base2 = gen_random(n, k3)
        for _ in range(300):
            c3 = [[rng.choice((1, -1)) * abs(l) for l in C] for C in base3]
            c2 = [[rng.choice((1, -1)) * abs(l) for l in C] for C in base2]
            mu = min_unsat(c3, c2, n)
            if best is None or mu > best[0]: best = (mu, c3, c2)
        mu, c3, c2 = best
        ex = exact_vc(c3, c2, n) - 9 * n
        assert ex == mu, (c3, c2, mu, ex)
        hist[(mu, ex)] = hist.get((mu, ex), 0) + 1
    print("T2c adversarial signs, 40 structures, VC = 9n + minUnsat asserted; histogram (minUnsat, VC - 9n):", sorted(hist.items()))
def t1b_t2():
    ok_lab = 0; rows = []
    for trial in range(14):
        n = rng.choice((3, 6, 6, 9))
        c3, c2 = bom_random(n)
        edges, N, part, E3, E2, cyc = gadget(c3, c2, n)
        lab, K = label(edges, N, E3)
        s, i, a = check_label(edges, N, part, lab, K)
        ok_lab += (s and i and a and all(sorted(part[v] for v in e) == [0, 1, 2] for e in edges))
        mu = min_unsat(c3, c2, n); vc = exact_vc(c3, c2, n)
        assert 3 * (vc - 9 * n) >= mu and vc <= 9 * n + mu, (n, mu, vc)
        rows.append((n, mu, vc - 9 * n))
    # copy-cycle instances from unsatisfiable 3-CNF (all 8 sign patterns on 3 variables): minUnsat(psi) = 1
    psi = [[s1 * 1, s2 * 2, s3 * 3] for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    c3, c2, n = bom_cycles(psi[:3], 3)      # 3 clauses, satisfiable, n = 9
    mu = min_unsat(c3, c2, n); vc = exact_vc(c3, c2, n); rows.append((n, mu, vc - 9 * n)); assert vc == 9 * n and mu == 0
    print("T1b gadget labelling (3-partite, constant sum, injective, antichain) ok on", ok_lab, "of 14 random bom formulas")
    print("T2  gap lemma holds on all; (n, minUnsat, VC - 9n):", rows)

# ---------------------------------------------------------------- T3
def t3():
    idx = list(itertools.product(range(2), repeat=4))
    bit = {t: i for i, t in enumerate(idx)}
    def tens(groups_a, fa, fb):
        """product of fa (function on coordinates groups_a, as dict->0/1 list) and fb on the complement"""
        gb = [g for g in range(4) if g not in groups_a]; m = 0
        for t in idx:
            if fa[tuple(t[g] for g in groups_a)] and fb[tuple(t[g] for g in gb)]: m |= 1 << bit[t]
        return m
    def funcs(k):
        keys = list(itertools.product(range(2), repeat=k))
        return [dict(zip(keys, v)) for v in itertools.product(range(2), repeat=len(keys)) if any(v)]
    slice_terms = set(); t22 = {}
    for g in range(4):
        for fa in funcs(1):
            for fb in funcs(3): slice_terms.add(tens([g], fa, fb))
    for sp in ([0, 1], [0, 2], [0, 3]):
        t22[tuple(sp)] = {tens(sp, fa, fb) for fa in funcs(2) for fb in funcs(2)}
    def rank_table(terms):
        rk = {0: 0}; frontier = {0}; r = 0
        while len(rk) < 65536:
            r += 1; new = set()
            for x in frontier:
                for t in terms:
                    y = x ^ t
                    if y not in rk: new.add(y)
            for y in new: rk[y] = r
            frontier = new
        return rk
    prk = rank_table(sorted(slice_terms | t22[(0, 1)] | t22[(0, 2)] | t22[(0, 3)]))
    r12 = rank_table(sorted(slice_terms | t22[(0, 1)]))
    def sc(Z):
        sl = [frozenset(t for t in Z if t[g] == a) for g in range(4) for a in range(2)]
        for k in range(0, 9):
            for c in itertools.combinations(sl, k):
                if set().union(*c) >= set(Z) if c else not Z: return k
    n97 = bad97 = n96 = bad96 = nconv = 0; hist = {}
    for m in range(1, 65536):
        Z = [t for t in idx if (m >> bit[t]) & 1]
        s = None
        # R097: some 3-coordinate projection injective and an antichain
        for tri in itertools.combinations(range(4), 3):
            pr = [tuple(t[g] for g in tri) for t in Z]
            if len(set(pr)) == len(pr) and not any(x != y and all(a <= b for a, b in zip(x, y)) for x in pr for y in pr):
                s = sc(Z); n97 += 1; hist[s] = hist.get(s, 0) + 1
                if prk[m] != s: bad97 += 1
                break
        # R096 (round 546 form): antichain for (lex(x1,x2), x3, x4)
        if not any(t != u and (t[0], t[1]) >= (u[0], u[1]) and t[2] >= u[2] and t[3] >= u[3] for t in Z for u in Z):
            s = sc(Z) if s is None else s; n96 += 1
            if r12[m] != s: bad96 += 1
    print("T3  max prk on 2x2x2x2 over F_2:", max(prk.values()), "| R097 supports:", n97, "failures:", bad97, "cover histogram:", hist,
          "| R096 supports:", n96, "failures:", bad96)
    # the d = 5 example for the reformulation of round 548 is checked by hand in the audit file

# ---------------------------------------------------------------- T4
def t4(n=3, trials=300):
    """groups X, Y, Z = F_2^n each; vectors of F_2^{3n} as (x, y, z) bitmasks"""
    fails = 0; tested = 0; dims = {}
    cells = list(itertools.product(range(n), repeat=3))
    for _ in range(trials):
        k = rng.randint(3, 3 * n - 1)
        gens = [rng.getrandbits(3 * n) for _ in range(k)]
        W = {0}
        for g in gens: W |= {w ^ g for w in W}
        W = sorted(W)
        sp = lambda w: (w & ((1 << n) - 1), (w >> n) & ((1 << n) - 1), w >> (2 * n))
        # trilinear forms vanishing as functions on W: solve linear system over F_2 in the n^3 coefficients
        rows = []
        for w in W:
            x, y, z = sp(w)
            rows.append(sum(1 << i for i, (a, b, c) in enumerate(cells) if (x >> a) & (y >> b) & (z >> c) & 1))
        piv = {}
        for r in rows:
            while r:
                h = r.bit_length() - 1
                if h in piv: r ^= piv[h]
                else: piv[h] = r; break
        # kernel basis by brute force elimination
        m = len(cells); basis = []
        red = dict(piv)
        for h in sorted(red):      # reduce to RREF
            for h2 in red:
                if h2 != h and (red[h2] >> h) & 1: red[h2] ^= red[h]
        free = [i for i in range(m) if i not in red]
        for f in free:
            v = 1 << f
            for h in red:
                if (red[h] >> f) & 1: v |= 1 << h
            basis.append(v)
        A = sorted({sp(w)[0] for w in W}); B = sorted({sp(w)[1] for w in W if sp(w)[0] == 0})
        C = sorted({sp(w)[2] for w in W if sp(w)[0] == 0 and sp(w)[1] == 0})
        dimW = len(W).bit_length() - 1
        assert len(A) * len(B) * len(C) == len(W)
        dims[len(basis)] = dims.get(len(basis), 0) + 1
        for F in basis:
            assert all(bin(F & r).count("1") % 2 == 0 for r in rows)
            tested += 1
            for a in A:
                for b in B:
                    for c in C:
                        val = 0
                        for i, (p, q, r_) in enumerate(cells):
                            if (F >> i) & 1 and (a >> p) & (b >> q) & (c >> r_) & 1: val ^= 1
                        if val: fails += 1
    print("T4  degeneration over F_2 (n = %d): %d subspaces, %d forms vanishing on W tested on A x B x C, failures: %d" % (n, trials, tested, fails))

t1(); t1b_t2(); t2b(); t2c(); t3(); t4()
