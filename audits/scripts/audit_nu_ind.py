#!/usr/bin/env python3
"""Second AI audit (run 33) of proofs/NU_IND_NP_HARD_CLAUDE.md (R136).
Independent implementation, standard library only.
  - builds G(phi) and a colouring by BACKTRACKING (not the greedy of Lemma 1), the support Z(phi);
  - checks: linear, degree 2, Lemma 0 against the definition of induced matching (random S);
  - Lemma 2 labels with random integers: zero cell sums, injective per coordinate;
    and an independent tightness test (generic point of the solution space of the zero-sum
    system modulo a large prime, no forced equality inside a coordinate);
  - nu_ind by exact search FROM THE DEFINITION (branching on cells, bound = trivial
    independent-set bound), compared with t(phi) and satisfiability (brute force).
Usage: python3 audit_nu_ind.py [seed] [number of random formulas]
"""
import random, sys, itertools, time
sys.setrecursionlimit(100000)

def build(phi, rng):
    occ = {}
    for ci, cl in enumerate(phi):
        assert len({abs(l) for l in cl}) == 3
        for i, l in enumerate(cl):
            occ.setdefault(abs(l), []).append((ci, i, l > 0))
    cells = []; idx = {}
    def cell(name):
        idx[name] = len(cells); cells.append(name); return idx[name]
    edges = {}   # frozenset({u,v}) -> colour
    attach_col = {}
    cyc = {}
    for x, oc in occ.items():
        L = 4 * len(oc)
        vs = [cell(('v', x, i)) for i in range(L)]
        cyc[x] = vs
        for j, (ci, i, pos) in enumerate(oc):
            p = 4 * j + (1 if pos else 0)
            attach_col[vs[p]] = (i, ci)
    for ci in range(len(phi)): cell(('c', ci))
    for v, (i, ci) in attach_col.items():
        edges[frozenset((v, idx[('c', ci)]))] = i
    # cycle colouring by backtracking over edges e_0..e_{L-1}
    for x, vs in cyc.items():
        L = len(vs); col = [None] * L
        order = list(range(L)); 
        def ok(i):
            for v in (i, (i + 1) % L):            # vertex v has edges e_{v-1}, e_v
                a, b = col[(v - 1) % L], col[v]
                if a is not None and b is not None and a == b: return False
                if vs[v] in attach_col:
                    r = attach_col[vs[v]][0]
                    if a == r or b == r: return False
            return True
        def rec(i):
            if i == L: return True
            cs = [0, 1, 2]; rng.shuffle(cs)
            for c in cs:
                col[i] = c
                if ok(i) and rec(i + 1): return True
            col[i] = None
            return False
        assert rec(0), "no colouring"
        for i in range(L):
            edges[frozenset((vs[i], vs[(i + 1) % L]))] = col[i]
    n = len(cells)
    coords = [[None] * 3 for _ in range(n)]
    for e, c in edges.items():
        for v in e:
            assert coords[v][c] is None, "colouring not proper"
            coords[v][c] = ('e',) + tuple(sorted(e))
    for v in range(n):
        for f in range(3):
            if coords[v][f] is None: coords[v][f] = ('p', v)
    Z = [tuple(c) for c in coords]
    t = sum(2 * len(oc) for oc in occ.values())
    return Z, cells, idx, edges, cyc, attach_col, occ, t

def check_support(Z):
    for f in range(3):
        cnt = {}
        for z in Z: cnt[z[f]] = cnt.get(z[f], 0) + 1
        assert max(cnt.values()) <= 2
    nb = [set() for _ in Z]
    byval = {}
    for v, z in enumerate(Z):
        for f in range(3): byval.setdefault((f, z[f]), []).append(v)
    for (f, _), vs in byval.items():
        if len(vs) == 2:
            a, b = vs
            assert b not in nb[a], "not linear"
            nb[a].add(b); nb[b].add(a)
    return nb

def induced_def(Z, S):
    S = list(S)
    for f in range(3):
        if len({Z[v][f] for v in S}) != len(S): return False
    Sf = [{Z[v][f] for v in S} for f in range(3)]
    Sset = set(S)
    return not any(v not in Sset and all(Z[v][f] in Sf[f] for f in range(3)) for v in range(len(Z)))

def induced_lemma0(nb, S):
    S = set(S)
    if any(nb[v] & S for v in S): return False
    return not any(v not in S and len(nb[v]) == 3 and nb[v] <= S for v in range(len(nb)))

def labels_lemma2(phi, Z, idx, cyc, attach_col, rng):
    x = {}
    dep = {}
    for xv, vs in cyc.items():
        L = len(vs)
        for i in range(L):
            x[('e',) + tuple(sorted((vs[i], vs[(i + 1) % L])))] = rng.randint(1, 10 ** 12)
    where = {v: (xv, p) for xv, vs in cyc.items() for p, v in enumerate(vs)}
    def gh(v):
        xv, p = where[v]; vs = cyc[xv]; L = len(vs)
        return ('e',) + tuple(sorted((vs[(p - 1) % L], v))), ('e',) + tuple(sorted((v, vs[(p + 1) % L])))
    att = {}
    for v, (i, ci) in attach_col.items(): att[(ci, i)] = v
    for ci in range(len(phi)):
        g1, h1 = gh(att[(ci, 0)])
        s = x[h1]
        for i in (1, 2):
            g, h = gh(att[(ci, i)]); s += x[g] + x[h]
        x[g1] = -s
    lab = dict(x)
    for (ci, i), v in att.items():
        g, h = gh(v)
        lab[('e',) + tuple(sorted((v, idx[('c', ci)])))] = -(x[g] + x[h])
    for v in where:
        if v not in attach_col:
            g, h = gh(v); lab[('p', v)] = -(x[g] + x[h])
    for z in Z: assert sum(lab[a] for a in z) == 0
    for f in range(3):
        vals = {z[f] for z in Z}
        assert len({lab[a] for a in vals}) == len(vals), "labels not injective"
    assert len(set(lab.values())) == len(lab)

def tight_generic(Z, rng, P=(1 << 61) - 1):
    """independent test: random solution of sum u_f(z_f) = 0 over F_P; tight iff injective per coordinate
    (generic point; one-sided error negligible)."""
    var = {}
    for z in Z:
        for f in range(3): var.setdefault((f, z[f]), len(var))
    nv = len(var)
    rows = []
    for z in Z:
        r = {var[(f, z[f])]: 1 for f in range(3)}
        rows.append(r)
    piv = {}
    for r in rows:
        r = dict(r)
        while r:
            j = min(r)
            if j in piv:
                c = r[j]; b = piv[j]
                for kk, vv in b.items():
                    nvv = (r.get(kk, 0) - c * vv) % P
                    if nvv: r[kk] = nvv
                    else: r.pop(kk, None)
            else:
                inv = pow(r[j], P - 2, P)
                piv[j] = {kk: vv * inv % P for kk, vv in r.items()}
                break
    assert len(piv) == len(Z)        # cell equations independent
    val = [None] * nv
    for j in sorted(range(nv), reverse=True):
        if j not in piv: val[j] = rng.randrange(P)
    for j in sorted(piv, reverse=True):
        val[j] = (-sum(vv * val[kk] for kk, vv in piv[j].items() if kk != j)) % P
    for z in Z: assert sum(val[var[(f, z[f])]] for f in range(3)) % P == 0
    for f in range(3):
        vs = [val[i] for (ff, _), i in var.items() if ff == f]
        if len(set(vs)) != len(vs): return False
    return True

def nu_ind_at_least(Z, nb, order, target, deadline):
    """exact: is there an induced matching (definition, via Lemma 0 form re-checked by the
    definition at the leaves) of size >= target? Branch on cells in 'order'."""
    n = len(Z); state = [0] * n      # 0 undecided, 1 in, -1 out
    pos = {v: i for i, v in enumerate(order)}
    # trivial bound on what the undecided suffix can add: computed greedily as number of undecided cells
    # not adjacent to a chosen cell, halved along consecutive runs in 'order' (cycle order) -> use simple bound
    found = [None]
    def surrounded_bad(v):
        return state[v] == -1 and len(nb[v]) == 3 and all(state[u] == 1 for u in nb[v])
    def bound(i):
        # undecided cells from position i; consecutive cells in order that are adjacent cannot both be chosen
        b = 0; run = 0; prev = None
        for j in range(i, n):
            v = order[j]
            free = not any(state[u] == 1 for u in nb[v])
            if free and prev is not None and prev in nb[v]: run += 1
            else:
                b += (run + 1) // 2; run = 1 if free else 0
            prev = v if free else None
            if not free: run = 0
        return b + (run + 1) // 2
    def rec(i, size):
        if time.time() > deadline: raise TimeoutError
        if size + bound(i) < target: return False
        if i == n:
            S = [v for v in range(n) if state[v] == 1]
            assert induced_def(Z, S)
            found[0] = S
            return True
        v = order[i]
        choices = []
        if not any(state[u] == 1 for u in nb[v]): choices.append(1)
        choices.append(-1)
        for c in choices:
            state[v] = c
            # check cells whose closed neighbourhood is now decided
            ok = True
            for w in [v] + list(nb[v]):
                if surrounded_bad(w): ok = False; break
            if ok and rec(i + 1, size + (c == 1)): return True
        state[v] = 0
        return False
    r = rec(0, 0)
    return r, found[0]

def sat(phi):
    vs = sorted({abs(l) for cl in phi for l in cl})
    for bits in itertools.product([False, True], repeat=len(vs)):
        a = dict(zip(vs, bits))
        if all(any(a[abs(l)] == (l > 0) for l in cl) for cl in phi): return a
    return None

def audit_formula(phi, rng, exact=True, budget=120):
    Z, cells, idx, edges, cyc, attach_col, occ, t = build(phi, rng)
    nb = check_support(Z)
    assert all(len(nb[idx[('c', ci)]]) == 3 for ci in range(len(phi)))
    # Lemma 0 against the definition on random sets (biased toward independent ones)
    n = len(Z); agree = 0
    for _ in range(300):
        S = set()
        for v in rng.sample(range(n), n):
            if rng.random() < 0.7 and (rng.random() < 0.05 or not (nb[v] & S)): S.add(v)
        assert induced_def(Z, S) == induced_lemma0(nb, S); agree += 1
    labels_lemma2(phi, Z, idx, cyc, attach_col, rng)
    assert tight_generic(Z, rng)
    a = sat(phi)
    res = None
    if a is not None:
        S = []
        for xv, vs in cyc.items():
            S += [v for p, v in enumerate(vs) if p % 2 == (0 if a[xv] else 1)]
        assert len(S) == t and induced_def(Z, S)
    if exact:
        order = [v for xv in cyc for v in cyc[xv]] + [idx[('c', ci)] for ci in range(len(phi))]
        # put clause cells right after... keep simple order; clause cells first is better for pruning
        order = [idx[('c', ci)] for ci in range(len(phi))] + [v for xv in cyc for v in cyc[xv]]
        dl = time.time() + budget
        over, _ = nu_ind_at_least(Z, nb, order, t + 1, dl)
        assert not over, "nu_ind > t: ERROR"
        eq, S = nu_ind_at_least(Z, nb, order, t, dl)
        assert eq == (a is not None), "nu_ind = t iff satisfiable FAILS"
        res = eq
    return n, t, a is not None, res

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 33
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    rng = random.Random(seed)
    t0 = time.time()
    # the smallest unsatisfiable formula with distinct variables: all 8 sign patterns on 3 variables
    unsat = [tuple(s * v for s, v in zip(sg, (1, 2, 3))) for sg in itertools.product((1, -1), repeat=3)]
    print("unsat 8 clauses:", audit_formula(unsat, rng, budget=400), "%.1fs" % (time.time() - t0))
    for drop in range(8):
        print(" minus clause %d:" % drop, audit_formula(unsat[:drop] + unsat[drop + 1:], rng, budget=400), "%.1fs" % (time.time() - t0))
    stats = {}
    for it in range(N):
        nvar = rng.randint(3, 5); m = rng.randint(1, 6)
        phi = []
        for _ in range(m):
            vs = rng.sample(range(1, nvar + 1), 3)
            phi.append(tuple(v * rng.choice((1, -1)) for v in vs))
        r = audit_formula(phi, rng)
        stats[(r[2], r[3])] = stats.get((r[2], r[3]), 0) + 1
    print("random formulas (satisfiable, nu_ind = t):", stats, "%.1fs" % (time.time() - t0))
    # structure only (no exact search) on larger formulas
    for it in range(200):
        nvar = rng.randint(3, 12); m = rng.randint(1, 30)
        phi = [tuple(v * rng.choice((1, -1)) for v in rng.sample(range(1, nvar + 1), 3)) for _ in range(m)]
        audit_formula(phi, rng, exact=False)
    print("200 larger formulas: support linear of degree 2, Lemma 0 = definition, Lemma 2 labels, generic tightness, satisfying S: all pass", "%.1fs" % (time.time() - t0))
