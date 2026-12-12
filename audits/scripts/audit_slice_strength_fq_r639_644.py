#!/usr/bin/env python3
"""Audit run 169, second item: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1012 to 1075 (rounds 639 to 644).
Standard library only.  python3 audits/scripts/audit_slice_strength_fq_r639_644.py
t1: R135: on random tight supports (integer constant-sum labels), (T1), (T2), Lemma A (nu_ind <= 1 implies slice or
    star, and then at most 3 cells outside a slice); Lemma B by exhaustion over F_2 and F_3 (no restriction of a star
    tensor to 2x2x2 equals <2>).
t2: F055 (round 641): tightness labels, nu = 3, nu_ind = 2, the restriction is <3> over Z; the degree-3 example of
    round 642: nu_ind = 2 and an explicit restriction onto <3> over Z.
t3: round 642 graph reformulation: induced matchings of a degree-2 tight support = non-surrounding independent
    sets of the cell graph (random degree-2 supports, exhaustive over subsets).
t4: round 643 (ii) penalty form and (iv) double subdivision, on K4, K33, the prism (exhaustive over independent sets).
t5: R136: gadget for random 3-CNF formulas (also clauses with repeated variables, which the graph argument allows):
    proper 3-edge-colouring with the prescribed free colours, realisation as a support, degree 2, tightness by
    generic integer labels, OPT by an exact method (clause choices x cycle DP), OPT = sum 2 k_x iff satisfiable;
    on the one-clause gadget nu_ind of the support by brute force."""
import itertools, random

def box_cells(Z, S):
    vals = [set(s[i] for s in S) for i in range(3)]
    return [h for h in Z if h not in S and all(h[i] in vals[i] for i in range(3))]

def is_matching(S):
    return all(len(set(s[i] for s in S)) == len(S) for i in range(3))

def nu_ind(Z, cap=None):
    best = 0
    for r in range(1, (cap or len(Z)) + 1):
        found = False
        for S in itertools.combinations(Z, r):
            if is_matching(S) and not box_cells(Z, S): found = True; break
        if not found: break
        best = r
    return best

def nu_match(Z):
    best = 0
    for r in range(1, len(Z) + 1):
        if any(is_matching(S) for S in itertools.combinations(Z, r)): best = r
        else: break
    return best

def random_tight(rng, n, ncells, spread=40):
    """cells (a, b, c) with injective random integer labels summing to 0"""
    A = rng.sample(range(-spread, spread), n); B = rng.sample(range(-spread, spread), n)
    C = rng.sample(range(-2 * spread, 2 * spread), n)
    cidx = {v: k for k, v in enumerate(C)}
    cells = [(i, j, cidx[-(A[i] + B[j])]) for i in range(n) for j in range(n) if -(A[i] + B[j]) in cidx]
    rng.shuffle(cells)
    return sorted(cells[:ncells])

def t1():
    rng = random.Random(640); nA = 0; ntot = 0
    for trial in range(4000):
        Z = random_tight(rng, rng.randint(3, 5), rng.randint(2, 7), spread=rng.choice((4, 6, 40)))
        if len(Z) < 2: continue
        ntot += 1
        for e, f in itertools.combinations(Z, 2):
            assert sum(e[i] == f[i] for i in range(3)) <= 1            # (T1)
        for q in itertools.combinations(Z, 4):                          # (T2)
            for x1, f1 in itertools.permutations(set(c[0] for c in q), 2) if len(set(c[0] for c in q)) == 2 else []:
                pass
        cells = set(Z)
        for (x1, x2, e3) in Z:
            for (f1, g2, e3b) in Z:
                if e3b == e3 and f1 != x1 and g2 != x2:
                    for x3 in set(c[2] for c in Z):
                        if x3 != e3: assert not ((f1, x2, x3) in cells and (x1, g2, x3) in cells)
        if nu_ind(Z, cap=2) <= 1:
            nA += 1
            in_slice = any(len(set(c[i] for c in Z)) == 1 for i in range(3))
            if not in_slice:
                ok = False
                for x in itertools.product(*[set(c[i] for c in Z) for i in range(3)]):
                    if all(sum(c[i] == x[i] for i in range(3)) >= 2 for c in Z): ok = True
                assert ok and len(Z) <= 3, Z
    print("t1: %d random tight supports: (T1), (T2) hold; %d with nu_ind <= 1, all in a slice or a star (stars have <= 3 cells)" % (ntot, nA))
    # Lemma B: star tensors, restrictions to 2x2x2, over F_p
    for p in (2, 3):
        V = list(itertools.product(range(p), repeat=2)); cnt = 0; bad = 0
        for xp, yp, zp, up, vp, wp in itertools.product(V, repeat=6):
            cnt += 1
            T = [[[(xp[i] * yp[j] * up[k] + xp[i] * vp[j] * zp[k] + wp[i] * yp[j] * zp[k]) % p for k in range(2)]
                  for j in range(2)] for i in range(2)]
            if all(T[i][j][k] == (1 if i == j == k else 0) for i in range(2) for j in range(2) for k in range(2)): bad += 1
        print("t1: Lemma B over F_%d: %d star tensors in format 2x2x2, equal to <2>: %d" % (p, cnt, bad))
        assert bad == 0

def restrict(cells, fa, fb, fc, r):
    """functionals as dicts index -> coefficient, one per new coordinate"""
    T = {}
    for (a, b, c) in cells:
        for i in range(r):
            for j in range(r):
                for k in range(r):
                    v = fa[i].get(a, 0) * fb[j].get(b, 0) * fc[k].get(c, 0)
                    if v: T[(i, j, k)] = T.get((i, j, k), 0) + v
    return {k: v for k, v in T.items() if v}

def tight_labels(cells):
    """search small integer labels, injective per part, sum 0 on cells (random restarts on a triangular system)"""
    rng = random.Random(1)
    na = max(c[0] for c in cells) + 1; nb = max(c[1] for c in cells) + 1; nc = max(c[2] for c in cells) + 1
    for _ in range(20000):
        A = rng.sample(range(-30, 30), na); B = rng.sample(range(-30, 30), nb)
        C = [None] * nc; ok = True
        for (a, b, c) in cells:
            v = -(A[a] + B[b])
            if C[c] is None: C[c] = v
            elif C[c] != v: ok = False; break
        if ok:
            Cs = [v for v in C if v is not None]
            if len(set(Cs)) == len(Cs): return A, B, C
    return None

def t2():
    H = [(0, 2, 3), (0, 4, 1), (1, 3, 1), (2, 4, 0), (3, 0, 1)]
    lab = tight_labels(H); assert lab
    T = restrict(H, [{3: 1}, {2: 1}, {0: 1, 1: -1}], [{0: 1}, {3: 1, 4: 1}, {2: 1}], [{1: 1}, {0: 1}, {3: 1}], 3)
    assert T == {(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1}
    print("t2: F055: tight (labels %s), nu = %d, nu_ind = %d, restriction = <3> over Z" % (lab, nu_match(H), nu_ind(H)))
    assert nu_match(H) == 3 and nu_ind(H) == 2
    H2 = [(0, 3, 1), (1, 1, 2), (2, 2, 0), (1, 0, 3), (1, 2, 1)]
    lab = tight_labels(H2); assert lab
    T = restrict(H2, [{0: 1}, {2: 1}, {1: 1}], [{3: 1}, {2: 1, 0: -1}, {1: 1}], [{1: 1, 3: 1}, {0: 1}, {2: 1}], 3)
    print("t2: degree-3 example of round 642: tight, nu_ind = %d, restriction (auditor's functionals) = %s" % (nu_ind(H2), sorted(T.items())))
    assert nu_ind(H2) == 2 and T == {(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1}

def cell_graph(Z):
    adj = {c: set() for c in Z}
    for e, f in itertools.combinations(Z, 2):
        if any(e[i] == f[i] for i in range(3)): adj[e].add(f); adj[f].add(e)
    return adj

def nonsurrounding(adj, S):
    S = set(S)
    if any(adj[s] & S for s in S): return False
    return not any(len(adj[v]) == 3 and adj[v] <= S for v in adj if v not in S)

def t3():
    rng = random.Random(642); n = 0
    while n < 300:
        Z = random_tight(rng, 5, rng.randint(4, 9), spread=6)
        if len(Z) < 4 or any(sum(1 for c in Z if c[i] == v) > 2 for i in range(3) for v in range(5)): continue
        adj = cell_graph(Z); n += 1
        for r in range(1, len(Z) + 1):
            for S in itertools.combinations(Z, r):
                assert (is_matching(S) and not box_cells(Z, S)) == nonsurrounding(adj, S)
    print("t3: %d random tight supports of degree <= 2: induced matchings = non-surrounding independent sets, all subsets" % n)

def indep_sets(adj, order):
    def rec(i, S, forb):
        if i == len(order):
            yield S; return
        v = order[i]
        yield from rec(i + 1, S, forb)
        if v not in forb: yield from rec(i + 1, S | {v}, forb | adj[v])
    yield from rec(0, frozenset(), frozenset())

def surrounded(adj, I):
    return sum(1 for v in adj if v not in I and len(adj[v]) == 3 and adj[v] <= I)

def tree_components(adj, I):
    rest = [v for v in adj if v not in I]; seen = set(); cnt = 0
    for v in rest:
        if v in seen: continue
        comp = {v}; stack = [v]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in I and w not in comp: comp.add(w); stack.append(w)
        seen |= comp
        edges = sum(1 for u in comp for w in adj[u] if w in comp) // 2
        if edges == len(comp) - 1 and all(len(adj[u]) == 3 for u in comp): cnt += 1
    return cnt

def t4():
    graphs = {"K4": [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
              "K33": [(i, 3 + j) for i in range(3) for j in range(3)],
              "prism": [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)],
              "K4 minus an edge": [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)],
              "claw": [(0, 1), (0, 2), (0, 3)],
              "K33 minus an edge": [(i, 3 + j) for i in range(3) for j in range(3) if (i, j) != (0, 0)]}
    nfalse = 0
    for name, E in graphs.items():
        V = sorted(set(v for e in E for v in e)); adj = {v: set() for v in V}
        for a, b in E: adj[a].add(b); adj[b].add(a)
        sets = list(indep_sets(adj, V))
        opt = max(len(I) for I in sets if surrounded(adj, I) == 0)
        pen = max(len(I) - surrounded(adj, I) for I in sets)
        adj2 = {v: set() for v in V}
        for a, b in E:
            p, q = ('s', a, b), ('s', b, a); adj2[p] = {a, q}; adj2[q] = {b, p}; adj2[a].add(p); adj2[b].add(q)
        order = sorted(adj2, key=str)
        opt2 = max(len(I) for I in indep_sets(adj2, order) if surrounded(adj2, I) == 0)
        # auditor's formula: all subsets I of V (not only independent ones)
        corr = max(len(I) - sum(1 for a, b in E if a in I and b in I) - tree_components(adj, set(I))
                   for r in range(len(V) + 1) for I in itertools.combinations(V, r))
        print("t4: %s: OPT = %d, penalty form (ii) = %d; double subdivision: OPT = |E| + %d; text (iv) predicts |E| + %d; auditor's formula |E| + %d"
              % (name, opt, pen, opt2 - len(E), pen, corr))
        assert opt == pen and opt2 == len(E) + corr
        nfalse += (opt2 != len(E) + pen)
    print("t4: statement (iv) of round 643 fails on %d of %d graphs" % (nfalse, len(graphs)))

# ---------- t5 ----------
def build_gadget(nvars, clauses):
    """clauses: list of 3 literals (var, sign) ; returns adj, colour of edges, cycles, attachments, clause vertices"""
    occ = {x: [] for x in range(nvars)}
    for ci, cl in enumerate(clauses):
        for li, (x, sgn) in enumerate(cl): occ[x].append((ci, li, sgn))
    adj = {}; col = {}; att = {}; cyc = {}
    def add(u, v, c):
        adj.setdefault(u, set()).add(v); adj.setdefault(v, set()).add(u); col[frozenset((u, v))] = c
    for x in range(nvars):
        k = len(occ[x])
        if k == 0: continue
        L = 4 * k; cyc[x] = [('y', x, i) for i in range(L)]
        free = {}
        for j, (ci, li, sgn) in enumerate(occ[x]):
            pos = 4 * j + 1 if sgn else 4 * j
            att[(ci, li)] = ('y', x, pos); free[pos] = li + 1
        # colour edge i = (i, i+1) by backtracking
        colours = [None] * L
        def ok(i):
            c = colours[i]; prev = colours[i - 1] if i > 0 else None
            if prev is not None and prev == c: return False
            if i in free and c == free[i]: return False
            if (i + 1) % L in free and c == free[(i + 1) % L]: return False
            if i == L - 1 and colours[0] == c: return False
            return True
        def bt(i):
            if i == L: return True
            for c in (1, 2, 3):
                colours[i] = c
                if ok(i) and bt(i + 1): return True
            colours[i] = None; return False
        assert bt(0)
        for i in range(L): add(cyc[x][i], cyc[x][(i + 1) % L], colours[i])
    for ci, cl in enumerate(clauses):
        for li in range(3): add(('c', ci), att[(ci, li)], li + 1)
    return adj, col, cyc, att

def support_from_graph(adj, col):
    cells = {}
    for v in adj:
        c = []
        for f in (1, 2, 3):
            nb = [u for u in adj[v] if col[frozenset((u, v))] == f]
            assert len(nb) <= 1                                   # proper colouring
            c.append(('e', frozenset((v, nb[0]))) if nb else ('p', v, f))
        cells[v] = tuple(c)
    return cells

def generic_labels(cells, rng):
    """solve sum of labels = 0 on every cell by Gaussian elimination over Q with random free values (Fractions)"""
    from fractions import Fraction
    vars_ = sorted(set((f, c[f]) for c in cells.values() for f in range(3)), key=str)
    idx = {v: i for i, v in enumerate(vars_)}
    rows = []
    for c in cells.values():
        r = [Fraction(0)] * len(vars_)
        for f in range(3): r[idx[(f, c[f])]] += 1
        rows.append(r)
    piv = {}; rk = 0
    for ccol in range(len(vars_)):
        p = next((i for i in range(rk, len(rows)) if rows[i][ccol]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        inv = 1 / rows[rk][ccol]; rows[rk] = [a * inv for a in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][ccol]:
                fct = rows[i][ccol]; rows[i] = [a - fct * b for a, b in zip(rows[i], rows[rk])]
        piv[ccol] = rk; rk += 1
    val = [None] * len(vars_)
    for ccol in range(len(vars_)):
        if ccol not in piv: val[ccol] = Fraction(rng.randrange(1, 10 ** 9))
    for ccol, r in piv.items():
        val[ccol] = -sum(rows[r][j] * val[j] for j in range(len(vars_)) if j not in piv)
    lab = {v: val[idx[v]] for v in vars_}
    for c in cells.values(): assert sum(lab[(f, c[f])] for f in range(3)) == 0
    for f in range(3):
        ls = [lab[v] for v in vars_ if v[0] == f]
        if len(set(ls)) != len(ls): return False
    return True

_cache = {}
def cycle_dp(status):
    """max independent set on a cycle; status[i] in 'f' (free), 'o' (outside S), 'g' (outside with an outside cycle
    neighbour). Returns -inf if infeasible."""
    if status in _cache: return _cache[status]
    L = len(status); best = -10 ** 9
    for s0 in (0, 1):
        for s1 in (0, 1):
            if s0 and s1: continue
            # dp over positions 1..L-1 with state (in[i-1], in[i]); check vertex i when in[i+1] is known
            dp = {(s0, s1): s0 + s1}
            for i in range(2, L + 1):
                nd = {}
                for (a, b), val in dp.items():
                    for c in ((0, 1) if i < L else (s0,)):
                        if b and c: continue
                        st = status[i - 1]                       # vertex i-1 has neighbours a (i-2) and c (i)
                        if st != 'f' and b: continue
                        if st == 'g' and a and c: continue
                        key = (b, c); v = val + (c if i < L else 0)
                        if nd.get(key, -1) < v: nd[key] = v
                dp = nd
            for (a, b), val in dp.items():                       # here a = in[L-1], b = in[0] = s0; check vertex 0
                st = status[0]
                if st != 'f' and s0: continue
                if st == 'g' and a and s1: continue
                best = max(best, val)
    _cache[status] = best
    return best

def gadget_opt(nvars, clauses, cyc, att):
    pos = {v: (v[1], v[2]) for x in cyc for v in cyc[x]}
    best = -1
    for choice in itertools.product(range(4), repeat=len(clauses)):   # 0 = clause vertex in S, 1..3 = witness literal
        st = {x: ['f'] * len(cyc[x]) for x in cyc}
        for ci, ch in enumerate(choice):
            for li in range(3):
                x, i = pos[att[(ci, li)]]
                if ch == 0: st[x][i] = 'g'
                elif ch == li + 1 and st[x][i] == 'f': st[x][i] = 'o'
        tot = sum(1 for ch in choice if ch == 0)
        for x in cyc:
            tot += cycle_dp(tuple(st[x]))
            if tot < 0: break
        best = max(best, tot)
    return best

def satisfiable(nvars, clauses):
    return any(all(any(a[x] == sgn for x, sgn in cl) for cl in clauses) for a in itertools.product((False, True), repeat=nvars))

def t5():
    rng = random.Random(644)
    # one-clause gadget: brute force on the support itself
    cl = [[(0, True), (1, True), (2, False)]]
    adj, col, cyc, att = build_gadget(3, cl); cells = support_from_graph(adj, col)
    Z = list(cells.values())
    assert len(Z) == 13 and all(sum(1 for c in Z if c[f] == v) <= 2 for f in range(3) for v in set(c[f] for c in Z))
    fmt = tuple(len(set(c[f] for c in Z)) for f in range(3))
    bf = max(len(S) for r in range(1, 8) for S in itertools.combinations(Z, r) if is_matching(S) and not box_cells(Z, S))
    print("t5: one-clause gadget: 13 cells, format %s (sorted %s), nu_ind by brute force on the support = %d, DP = %d, tight: %s"
          % (fmt, sorted(fmt), bf, gadget_opt(3, cl, cyc, att), generic_labels(cells, rng)))
    assert bf == 6 == gadget_opt(3, cl, cyc, att)
    # small graphs: DP against brute force over independent sets
    nb = 0
    for trial in range(25):
        nv = rng.randint(1, 3); ncl = rng.randint(1, 2)
        cls = [[(rng.randrange(nv), rng.random() < 0.5) for _ in range(3)] for _ in range(ncl)]
        adj, col, cyc, att = build_gadget(nv, cls)
        if len(adj) > 26: continue
        order = sorted(adj, key=str)
        bfv = max(len(I) for I in indep_sets(adj, order) if surrounded(adj, I) == 0)
        assert bfv == gadget_opt(nv, cls, cyc, att); nb += 1
    print("t5: exact method (clause choices x cycle DP) = brute force on %d small gadgets" % nb)
    nsat = nuns = 0; ntight = 0; ninst = 0
    def run(nv, cls, distinct):
        nonlocal nsat, nuns, ntight, ninst
        adj, col, cyc, att = build_gadget(nv, cls)
        assert max(len(a) for a in adj.values()) <= 3
        cells = support_from_graph(adj, col)
        Zs = list(cells.values()); assert len(set(Zs)) == len(Zs)
        for f in range(3):
            cnt = {}
            for c in Zs: cnt[c[f]] = cnt.get(c[f], 0) + 1
            assert max(cnt.values()) <= 2
        tight = generic_labels(cells, rng); assert tight; ntight += 1
        target = sum(len(cyc[x]) // 2 for x in cyc)
        opt = gadget_opt(nv, cls, cyc, att); sat = satisfiable(nv, cls)
        assert opt <= target and (opt == target) == sat, (cls, opt, target, sat)
        ninst += 1; nsat += sat; nuns += (not sat)
    for trial in range(60):
        nv = rng.randint(3, 4); ncl = rng.randint(1, 7)
        cls = [[(x, rng.random() < 0.5) for x in rng.sample(range(nv), 3)] for _ in range(ncl)]
        run(nv, cls, True)
    for trial in range(60):                                       # repeated variables allowed: more unsatisfiable cases
        nv = rng.randint(1, 2); ncl = rng.randint(2, 6)
        cls = [[(rng.randrange(nv), rng.random() < 0.5) for _ in range(3)] for _ in range(ncl)]
        run(nv, cls, False)
    full = [[(0, a), (1, b), (2, c)] for a in (False, True) for b in (False, True) for c in (False, True)]
    run(3, full, True)                                             # the 8-clause unsatisfiable formula on 3 variables
    for drop in range(8): run(3, full[:drop] + full[drop + 1:], True)
    print("t5: %d gadgets (%d satisfiable, %d unsatisfiable): subcubic, properly coloured, degree 2, tight (%d of %d), OPT <= sum 2k, equality iff satisfiable"
          % (ninst, nsat, nuns, ntight, ninst))

if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5()
